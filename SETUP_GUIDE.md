# Setup Guide for Personal Homepage

## Getting Started

### 1. First Time Setup

1. **Install dependencies:**
   ```bash
   npm install
   ```

2. **Add your images:**
   - Navigate to `/public/images/`
   - Add the following images (see `/public/images/README.md` for details):
     - `sml.jpg` - Your profile photo
     - `diffmoe.png` - DiffMoE project thumbnail
     - `flowturbo.png` - FlowTurbo project thumbnail
     - `nmi25.png` - AdaptiveNN project thumbnail
     - `voidage-correction.png` - Voidage correction project thumbnail

3. **Run the development server:**
   ```bash
   npm run dev
   ```
   
   Open `http://localhost:5173` in your browser to see the site.

## Customizing Content

### Profile Section
Edit `/src/components/sections/Profile.vue`:
- Update your name, bio, and description
- Modify contact information and links
- Change email, GitHub, phone, and WeChat

### News Section
Edit `/src/components/sections/News.vue`:
- Add or remove news items
- Update dates and content
- Modify the `newsItems` array in the `data()` function

### Publications Section
Edit `/src/components/sections/Publications.vue`:
- Add or update publications
- Modify the `publications` array with:
  - Title
  - Authors (use `<strong>Your Name</strong>` for emphasis)
  - Venue
  - Image path
  - Project page URL
  - Links (arXiv, code, etc.)
  - Description

### Awards Section
Edit `/src/components/sections/Awards.vue`:
- Update scholarships in the `scholarships` array
- Update other awards in the `otherAwards` array
- Each item has a `title` and `date`

### Miscellaneous Section
Edit `/src/components/sections/Miscellaneous.vue`:
- Update your interests
- Modify sports activities
- Add any other personal information

## Styling Changes

### Global Styles
Edit `/src/App.vue`:
- Change background gradient colors
- Modify link colors
- Update typography

### Component Styles
Each component has its own `<style scoped>` section:
- Colors: Search for `#667eea` (primary color) and `#212529` (text color)
- Spacing: Modify padding and margin values
- Hover effects: Adjust transition and transform properties

### Color Scheme
Current colors:
- Primary: `#667eea` (purple-blue)
- Text: `#212529` (dark gray)
- Secondary text: `#495057`
- Muted text: `#868e96`
- Background: Linear gradient `#f8f9fa` to `#e9ecef`
- Cards: `#ffffff`

To change colors globally:
1. Search for the hex color codes in all `.vue` files
2. Replace with your preferred colors
3. Maintain consistent color usage across components

## Navigation

The navigation menu is in `/src/components/Main.vue`:
- Add/remove items from the `navItems` array
- Each item needs:
  - `label`: Display name
  - `href`: Section ID (must match `id` in template)

## Deployment

### For GitHub Pages

1. **Update vite.config.js:**
   ```javascript
   // If your repo is username.github.io
   base: '/',
   
   // If your repo is named 'page' or something else
   base: '/page/',
   ```

2. **Build the project:**
   ```bash
   npm run build
   ```

3. **Deploy:**
   - Push the `dist` folder to `gh-pages` branch, or
   - Use GitHub Actions (see `.github/workflows` if configured)

4. **Configure GitHub Pages:**
   - Go to repository Settings → Pages
   - Select `gh-pages` branch as source
   - Save and wait for deployment

### Testing Production Build Locally

```bash
npm run build
npm run preview
```

This will serve the production build at `http://localhost:4173`

## Troubleshooting

### Images Not Showing
- Check that images are in `/public/images/`
- Verify file names match exactly (case-sensitive)
- Clear browser cache

### Build Errors
- Run `npm install` to ensure all dependencies are installed
- Check console for specific error messages
- Verify all import statements in `.vue` files

### Styling Issues
- Check browser DevTools for CSS conflicts
- Ensure all style tags have `scoped` attribute if styles should be component-specific
- Clear browser cache and hard reload (Cmd+Shift+R on Mac)

### Navigation Not Working
- Verify section IDs in template match `href` values in `navItems`
- Check that all section components are imported in `Main.vue`

## Tips

1. **Test locally first:** Always test changes with `npm run dev` before building
2. **Commit often:** Use git to track changes and revert if needed
3. **Mobile responsive:** Test the site on different screen sizes
4. **Image optimization:** Compress images before adding them to reduce load time
5. **Browser testing:** Check the site in Chrome, Firefox, and Safari

## Need Help?

- Check the main README.md for more information
- Review Vue.js documentation: https://vuejs.org/
- Element Plus components: https://element-plus.org/

## Quick Commands Reference

```bash
# Install dependencies
npm install

# Run development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview

# Clean install (if you have issues)
rm -rf node_modules package-lock.json
npm install
```
