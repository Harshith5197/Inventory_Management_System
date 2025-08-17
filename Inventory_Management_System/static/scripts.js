// ==========================
// Inventory System Scripts
// ==========================

// Confirm before deleting a product
function confirmDelete(event) {
    if (!confirm("⚠️ Are you sure you want to delete this product?")) {
        event.preventDefault(); // Cancel navigation if user clicks "Cancel"
    }
}

// Highlight low stock rows dynamically
document.addEventListener("DOMContentLoaded", function () {
    let rows = document.querySelectorAll("table tr");

    rows.forEach(row => {
        let cells = row.querySelectorAll("td");
        if (cells.length > 0) {
            let quantity = parseInt(cells[3].innerText);
            let reorder = parseInt(cells[5].innerText);

            if (quantity < reorder) {
                row.style.backgroundColor = "#f8d7da"; // light red
                row.title = "⚠️ Low Stock"; // tooltip
            }
        }
    });
});

// Show success alert when coming back from add/update/sell
function showMessage(msg) {
    let alertBox = document.createElement("div");
    alertBox.textContent = msg;
    alertBox.style.background = "#d4edda";
    alertBox.style.color = "#155724";
    alertBox.style.padding = "10px";
    alertBox.style.margin = "10px 0";
    alertBox.style.border = "1px solid #c3e6cb";
    alertBox.style.borderRadius = "5px";

    document.body.prepend(alertBox);

    setTimeout(() => {
        alertBox.remove();
    }, 3000); // auto-remove after 3s
}
