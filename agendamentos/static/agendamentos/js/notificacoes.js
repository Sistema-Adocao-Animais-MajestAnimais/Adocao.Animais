document.addEventListener("DOMContentLoaded", () => {
    const notificationItems = document.querySelectorAll(".notification-item");

    const markAllButton = document.getElementById("mark-all-read");
    const unreadSummary = document.getElementById("summary-unread");
    const readSummary = document.getElementById("summary-read");

    if (!markAllButton || !unreadSummary || !readSummary) {
        return;
    }

    function markAsRead(item) {
        item.classList.remove("unread");

        const indicator = item.querySelector(".unread-indicator");
        indicator?.remove();
    }

    function updateSummary() {
        const unread = document.querySelectorAll(
            ".notification-item.unread"
        ).length;

        const read = notificationItems.length - unread;

        unreadSummary.textContent = unread;
        readSummary.textContent = read;

        markAllButton.disabled = unread === 0;

        if (unread === 0) {
            markAllButton.textContent = "Todas marcadas como lidas";
        } else {
            markAllButton.textContent = "Marcar todas como lidas";
        }
    }

    notificationItems.forEach((item) => {
        item.addEventListener("click", (event) => {
            // Não interfere na navegação dos links.
            if (event.target.closest("a")) {
                return;
            }

            markAsRead(item);
            updateSummary();
        });
    });

    markAllButton.addEventListener("click", () => {
        notificationItems.forEach(markAsRead);
        updateSummary();
    });

    updateSummary();
});