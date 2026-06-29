// frontend/theme.js — 所有页面共用
(function() {
    const KEY = 'ai_theme';
    const root = document.documentElement;

    function setTheme(t) {
        root.setAttribute('data-theme', t);
        try { localStorage.setItem(KEY, t); } catch(_) {}
        // 触发事件，让其他页面同步
        window.dispatchEvent(new CustomEvent('themeChanged', { detail: { theme: t } }));
    }

    function getTheme() {
        try { return localStorage.getItem(KEY) || 'youth'; } catch(_) { return 'youth'; }
    }

    // 监听 storage 变化（跨标签页同步）
    window.addEventListener('storage', function(e) {
        if (e.key === KEY) setTheme(e.newValue || 'youth');
    });

    // 监听本页面的主题变化事件
    window.addEventListener('themeChanged', function(e) {
        setTheme(e.detail.theme);
    });

    // 初始化
    setTheme(getTheme());

    // 暴露给全局（供 HTML 中的 onclick 使用）
    window.switchTheme = function(t) { setTheme(t); };
})();