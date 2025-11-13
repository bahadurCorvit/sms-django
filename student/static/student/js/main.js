// Example: Highlight active link
const links = document.querySelectorAll('header nav a');
links.forEach(link => {
    if (link.href === window.location.href) {
        link.style.fontWeight = 'bold';
        link.style.textDecoration = 'underline';
    }
});
