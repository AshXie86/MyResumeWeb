/** @type {import('tailwindcss').Config} */
/* 与原先 CDN 版 tailwind.config 保持一致；字体族新增本地中文子集字体。
   修改页面样式后运行 `npm run build:css` 重新生成 assets/tailwind.css。 */
module.exports = {
  content: ['./index.html', './project.html', './experience.html', './contact.html', './bhm.html'],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        background: 'var(--c-background)',
        foreground: 'var(--c-foreground)',
        card: 'var(--c-card)',
        primary: 'var(--c-primary)',
        'primary-foreground': 'var(--c-primary-foreground)',
        'primary-ink': 'var(--c-primary-ink)',
        'invert-bg': 'var(--c-invert-bg)',
        'invert-fg': 'var(--c-invert-fg)',
        'invert-muted': 'var(--c-invert-muted)',
        secondary: 'var(--c-secondary)',
        accent: 'var(--c-accent)',
        muted: 'var(--c-muted)',
        'muted-foreground': 'var(--c-muted-foreground)',
        border: 'var(--c-border)',
        success: 'var(--c-success)'
      },
      fontFamily: {
        sans: ['system-ui', '-apple-system', 'BlinkMacSystemFont', '"SF Pro SC"', '"PingFang SC"', '"Microsoft YaHei"', '"Segoe UI"', '"Helvetica Neue"', '"Noto Sans SC Subset"', 'sans-serif'],
        mono: ['"SF Mono"', '"JetBrains Mono"', 'ui-monospace', 'Consolas', '"PingFang SC"', '"Microsoft YaHei"', '"Noto Sans SC Subset"', 'monospace']
      },
      borderRadius: {
        sm: '0.5rem',
        md: '0.75rem',
        lg: '1rem',
        xl: '1.5rem'
      },
      boxShadow: {
        't-2xs': 'var(--s-2xs)',
        't-xs': 'var(--s-xs)',
        't-sm': 'var(--s-sm)',
        't-md': 'var(--s-md)',
        't-lg': 'var(--s-lg)'
      }
    }
  },
  plugins: [
    require('@tailwindcss/forms'),
    require('@tailwindcss/typography'),
    require('@tailwindcss/aspect-ratio')
  ]
};
