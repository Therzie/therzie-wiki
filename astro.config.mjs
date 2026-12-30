// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// GitHub Pages: https://<owner>.github.io/<repo>/
// Change SITE_OWNER / SITE_REPO here (or set them in the deploy workflow) once the repo exists.
const owner = process.env.SITE_OWNER ?? 'therzie';
const repo = process.env.SITE_REPO ?? 'therzie-wiki';
const base = process.env.SITE_BASE ?? `/${repo}`;

export default defineConfig({
  site: `https://${owner}.github.io`,
  base,
  trailingSlash: 'always',
  integrations: [
    starlight({
      title: 'Therzie Mods Wiki',
      description: 'Weapons, armor, creatures and progression for the Therzie mods for Valheim.',
      logo: { src: './src/assets/mark.svg' },
      favicon: '/favicon.png',
      customCss: [
        '@fontsource/noto-sans-runic/400.css',
        './src/styles/custom.css',
      ],
      components: {
        ThemeProvider: './src/components/ForceDark.astro',
        ThemeSelect: './src/components/Empty.astro',
      },
      social: [{ icon: 'github', label: 'GitHub', href: `https://github.com/${owner}/${repo}` }],
      lastUpdated: true,
      sidebar: [
        { label: 'Start', link: '/' },
        {
          label: 'Warfare',
          items: [
            { label: 'Overview', link: '/warfare/' },
            { label: 'Weapons', link: '/warfare/weapons/' },
            { label: 'Shields', link: '/warfare/shields/' },
            { label: 'Ammo', link: '/warfare/ammo/' },
            { label: 'Bombs', link: '/warfare/bombs/' },
            { label: 'Meads - Potions', link: '/warfare/meads/' },
            { label: 'Pieces', link: '/warfare/pieces/' },
            { label: 'Items', link: '/warfare/items/' },
            {
              label: 'Guide',
              collapsed: true,
              items: [
                { label: 'The Forge Path', link: '/warfare/forge-path/' },
                { label: 'The Arsenal', link: '/warfare/arsenal/' },
                { label: 'Relics of the Forsaken', link: '/warfare/relics/' },
                { label: 'The Runeforge', link: '/warfare/runeforge/' },
                { label: "The Fletcher's Hall", link: '/warfare/fletchers-hall/' },
                { label: 'Veins in an Existing World', link: '/warfare/world-commands/' },
              ],
            },
            { label: 'Changelog', link: '/warfare/changelog/' },
          ],
        },
        {
          label: 'Armory',
          items: [
            { label: 'Armor sets', link: '/armory/' },
            { label: 'Changelog', link: '/armory/changelog/' },
          ],
        },
        {
          label: 'Monstrum',
          items: [
            { label: 'Creatures', link: '/monstrum/' },
            { label: 'Weaknesses', link: '/monstrum/weaknesses/' },
            { label: 'Food', link: '/monstrum/food/' },
            { label: 'Items', link: '/monstrum/items/' },
            { label: 'Locations', link: '/monstrum/locations/' },
            { label: 'Changelog', link: '/monstrum/changelog/' },
          ],
        },
        {
          label: 'Monstrum 2.0 (Early Access)',
          items: [
            { label: 'Overview', link: '/monstrum2/' },
            { label: 'Creatures', link: '/monstrum2/creatures/' },
            { label: 'Asmodeus', link: '/monstrum2/asmodeus/' },
            { label: 'Svält', link: '/monstrum2/svalt/' },
            { label: 'Vrykolathas', link: '/monstrum2/vrykolathas/' },
            { label: 'Runehorn', link: '/monstrum2/runehorn/' },
            { label: 'Boss weapons', link: '/monstrum2/boss-weapons/' },
            { label: 'Taming and mounts', link: '/monstrum2/taming-and-mounts/' },
            { label: 'Items and food', link: '/monstrum2/items/' },
            { label: 'Locations', link: '/monstrum2/locations/' },
            { label: 'Console commands', link: '/monstrum2/console-commands/' },
            { label: 'Config', link: '/monstrum2/config/' },
            { label: 'Changelog', link: '/monstrum/changelog-2-0/' },
          ],
        },
        {
          label: 'Wizardry',
          items: [
            { label: 'Staffs', link: '/wizardry/' },
            { label: 'Armor', link: '/wizardry/armor/' },
            { label: 'Items', link: '/wizardry/items/' },
            { label: 'Food', link: '/wizardry/food/' },
            { label: 'Meads - Potions', link: '/wizardry/meads/' },
            { label: 'Scrolls', link: '/wizardry/scrolls/' },
            { label: 'Creatures', link: '/wizardry/creatures/' },
            { label: 'Changelog', link: '/wizardry/changelog/' },
          ],
        },
        {
          label: 'TherzieLibrary',
          items: [
            { label: 'Console commands', link: '/library/console-commands/' },
            { label: 'Changelog', link: '/library/changelog/' },
          ],
        },
        {
          label: 'Legacy pre 1.0 Wiki',
          collapsed: true,
          items: [
            { label: 'Fire & Ice weapons', link: '/warfare-fi/' },
            { label: 'Fire & Ice armor', link: '/warfare-fi/armor/' },
            { label: 'Fire & Ice items', link: '/warfare-fi/items/' },
          ],
        },
        { label: 'Materials', link: '/materials/' },
        { label: 'About', slug: 'about' },
      ],
      head: [
        { tag: 'meta', attrs: { name: 'theme-color', content: '#0d1014' } },
        // load the heading font before first paint
        { tag: 'link', attrs: { rel: 'preload', href: `${base}/fonts/Norse-Bold.otf`, as: 'font', type: 'font/otf', crossorigin: 'anonymous' } },
      ],
    }),
  ],
});
