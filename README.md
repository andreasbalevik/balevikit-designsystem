# Balevikit for Designsystemet

This Hugo theme uses Digdir's generated profiles and component CSS. Hugo and Tailwind handle page composition. The initial layout, navigation, image and translation partials are carried forward from the Balevikit theme under its included license.

In the client project, set `params.design_profile` to a generated profile name. Mount `node_modules/@digdir/designsystemet-css/dist/src/index.css` at `assets/css/digdir.css`. Store generated CSS at `assets/css/profiles/<name>.css`. The base layout loads the component CSS and profile together. The site's npm lockfile pins the generator and the component CSS.

Use `components/action-link.html` for primary and secondary navigation actions styled as Digdir buttons. Use `components/notice.html` for static editorial notices, and keep the Digdir skip link in the base layout. The page layouts, galleries, responsive images and editorial sections remain Balevikit patterns. Tailwind utilities style layout, and resolve the generated colours through the theme's semantic aliases. Define profile colours in the generator configuration. Verify both theme CSS and contrast in the rendered page after an upgrade.

## Contact email

Render `components/contact-email.html` with `email` and `subject`. Pass a unique `id` if the page has multiple instances. The reusable component supports English, German, Bokmål and Nynorsk, with labelled Digdir inputs, validation messages and an email draft link. It does not have a submission backend. The visitor reviews and sends the draft from their email app. The existing contact email remains available when JavaScript is disabled.
