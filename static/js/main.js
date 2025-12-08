// Main JS - Central client utilities
console.log('Main JS loaded');

// Theme initialization
function initializeTheme() {
    if (localStorage.getItem('theme') === 'dark') {
        document.documentElement.classList.add('dark');
    }
}

// Initialize on load
document.addEventListener('DOMContentLoaded', initializeTheme);
