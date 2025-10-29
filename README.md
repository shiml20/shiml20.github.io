# Minglei Shi - Personal Homepage

This is the personal academic homepage of Minglei Shi / Serry (史明磊), built with Vue.js.

## About

I am a first-year Ph.D student in the Department of Automation at Tsinghua University, advised by Prof. Jiwen Lu and Prof. Jie Zhou. My research focuses on world models and multi-modal generative models.

## Features

- **Profile Section**: Introduction and contact information
- **News**: Latest updates and announcements
- **Publications**: Academic papers with links to project pages, arXiv, and code
- **Honors & Awards**: Scholarships and achievements
- **Miscellaneous**: Personal interests and activities

## Technologies Used

- Vue 3
- Vite
- Element Plus
- Modern CSS with gradient backgrounds and smooth animations

## Quick Start

### 1. Install Dependencies

```bash
npm install
```

### 2. Add Your Images

Add the following images to `/public/images/`:
- `sml.jpg` - Your profile photo
- `diffmoe.png` - DiffMoE project thumbnail
- `flowturbo.png` - FlowTurbo project thumbnail
- `nmi25.png` - AdaptiveNN project thumbnail
- `voidage-correction.png` - Voidage correction project thumbnail

See `/public/images/README.md` for detailed specifications.

### 3. Run Development Server

```bash
npm run dev
```

The site will be available at `http://localhost:5173`

### 4. Build for Production

```bash
npm run build
```

### 5. Preview Production Build

```bash
npm run preview
```

## Customization

### Update Personal Information

Edit the following Vue components in `/src/components/sections/`:

- **Profile.vue** - Update your bio, contact information, and links
- **News.vue** - Add or modify news items
- **Publications.vue** - Update your publications list
- **Awards.vue** - Modify scholarships and awards
- **Miscellaneous.vue** - Update interests and activities

### Navigation

The navigation menu is automatically generated based on sections in `Main.vue`. To add or remove sections:

1. Edit the `navItems` array in `/src/components/Main.vue`
2. Add or remove corresponding section components

### Styling

Global styles are in `/src/App.vue`. Component-specific styles are scoped within each component.

## Deployment to GitHub Pages

### 1. Update vite.config.js

Set the `base` option to match your repository:

```javascript
// If repo name is username.github.io
base: '/',

// If repo name is something else (e.g., 'page')
base: '/page/',
```

### 2. Build and Deploy

```bash
npm run build
```

Then push the `dist` folder to the `gh-pages` branch, or use a GitHub Action for automatic deployment.

### 3. Configure GitHub Pages

In your repository settings, set GitHub Pages to use the `gh-pages` branch.

## Project Structure

```
personal_page/
├── public/
│   └── images/          # Image assets
├── src/
│   ├── components/
│   │   ├── sections/    # Page sections (Profile, News, etc.)
│   │   └── Main.vue     # Main layout component
│   ├── App.vue          # Root component with global styles
│   └── main.js          # Application entry point
├── index.html           # HTML template
├── package.json         # Dependencies
└── vite.config.js       # Vite configuration
```

## Contact

- Email: sml25@mails.tsinghua.edu.cn
- GitHub: [shiml20](https://github.com/shiml20/)

## License

This project is based on the [academic-project-page-template-vue](https://github.com/junyaohu/academic-project-page-template-vue) template.

There we have deploy the front-end for you, you should only build your own cloud functions.

See [here](https://twikoo.js.org/backend.html) for more details. We recomment that you use [vercel](https://twikoo.js.org/backend.html#vercel-%E9%83%A8%E7%BD%B2) to do this. This can be more arbitrary, depending on you.

After building your own cloud functions, you can edit the config in `src/components/sections/Comment.vue`:

```
// Fill in envId for Tencent Cloud environment; fill in address for Vercel environment (https://xxx.versel.app)
envId: 'https://<YOUR WEBSITE LINK>.vercel.app', 
// default: 'ap-shanghai'，Tencent Cloud: 'ap-shanghai' / 'ap-guangzhou'; Vercel: ''
region: '', 
// comment area language， more supported languages: https://github.com/twikoojs/twikoo/blob/main/src/client/utils/i18n/index.js
lang: 'zh-CN',
```

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=JunyaoHu/academic-project-page-template-vue&type=Date)](https://star-history.com/#JunyaoHu/academic-project-page-template-vue&Date)

## Acknowledgments
Parts of this project page were adopted from the [Nerfies](https://nerfies.github.io/) page.

## Website License
<a rel="license" href="http://creativecommons.org/licenses/by-sa/4.0/"><img alt="Creative Commons License" style="border-width:0" src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" /></a><br />This work is licensed under a <a rel="license" href="http://creativecommons.org/licenses/by-sa/4.0/">Creative Commons Attribution-ShareAlike 4.0 International License</a>.
