# Odoo 20 Dark Mode — Community

Dark mode for the **whole Odoo 20 Community backend**, not just a few screens.

Odoo Community already ships the dark stylesheets for its apps — 67 `*.dark.scss`
files across 16 core addons (mail, html_editor, html_builder, web, website,
hr_holidays, survey, mass_mailing, loyalty, …), all registered in the
`web.assets_web_dark` bundle. What Community does *not* ship is the switch that
loads that bundle, nor the dark colour palette (both live in `web_enterprise`).

This module supplies exactly those two missing pieces, so the dark styling that is
already in core actually turns on.

- **Maintainer:** Harsh Pandav
- **License:** AGPL-3
- **Tested on:** Odoo 20 (master / 19.5 alpha)

## How it works

1. `ir.http.color_scheme()` in `web` is hardcoded to return `"light"`. This module
   overrides it to return the user's preference.
2. `webclient_templates.xml` reads that value and calls `web.assets_web_dark`
   instead of `web.assets_web` for CSS — pulling in every core addon's dark SCSS.
3. The module prepends its own dark palette before core's
   `primary_variables.scss` / `secondary_variables.scss` / `bootstrap_overridden.scss`,
   plus `bs_functions_overrides.dark.scss`, which inverts Bootstrap's
   `tint-color()` / `shade-color()` so core's light-mode maths produces dark output.
4. Ten component overrides patch the spots where core assumed a light background
   (tags, badges, colorlist, notebook, searchview, calendar, kanban, bottom sheet,
   properties field).
5. The choice is stored in the `color_scheme` cookie and on the user's
   `res.users.settings` record, so it survives logout and follows the user across
   devices.

## Usage

**Manual toggle** — a *Dark Mode* switch appears in the user menu (top right).
Flipping it writes the preference to your user and reloads.

**Follow the OS theme** — in *Preferences → Other*, tick
**Device Dependent Dark Mode**. The server then honours the browser's
`Sec-CH-Prefers-Color-Scheme` header (Chrome, Edge) and falls back to a
`matchMedia("(prefers-color-scheme: dark)")` check client-side for browsers that
do not send it (Firefox, Safari). With this on, the manual switch is hidden — the
OS decides.

Responses carry `Vary` and `Accept-CH` headers for `Sec-CH-Prefers-Color-Scheme`
so proxies do not serve a cached light page to a dark-mode client.

## Installation

Drop the module in your addons path and install it. It only depends on `web`.

It declares `excludes: ["web_enterprise"]` — Enterprise has its own dark mode, and
installing both would fight over the same variables.

## Scope

**Covered:** the entire backend web client and every Community app rendered inside
it — lists, forms, kanban, calendar, pivot, graph, Discuss, the HTML editor and
website builder UI, settings, dashboards.

**Not covered:**

- **Website / portal frontend.** Public-facing pages use `web.assets_frontend`,
  for which core ships no dark bundle. Dark mode there is a website-theme job.
- **Point of Sale.** POS has its own dark mode already in Community, driven by a
  separate `pos_color_scheme` cookie and the `point_of_sale.assets_prod_dark`
  bundle. It is independent of this module and needs no glue.
- **Third-party addons that hardcode colours.** Any module writing literal hex
  values instead of using Odoo's SCSS variables will stay light. The fix is a
  `*.dark.scss` file in that module added to `web.assets_web_dark`.

## Known rough edges

- Images with transparent backgrounds are forced onto white (`o_field_image`,
  attachment images) — a transparent logo drawn for light backgrounds is
  unreadable otherwise.
- The calendar palette drops colours that read badly on dark. If you have more
  calendar users than colours, the extras fall back to the view background. Core
  Enterprise has the same behaviour.

## Credits

Owned and maintained by **Harsh Pandav**.

The AGPL-3 licence and the copyright notices in the source headers are retained
as the licence requires: earlier work by Florian Kantelberg (initOS GmbH) and
Liam Noonan (Pyxiris).
