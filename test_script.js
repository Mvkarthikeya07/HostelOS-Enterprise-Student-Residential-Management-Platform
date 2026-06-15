

function filterTable() {
    const filter = document.getElementById('categoryFilter').value.toLowerCase();
    const rows = document.querySelectorAll('#complaintsTable tbody tr.table-row');
    rows.forEach(row => {
        const cat = row.dataset.category || '';
        if (filter === 'all') {
            row.style.setProperty('display', '', 'important');
        } else if (cat.includes(filter)) {
            row.style.setProperty('display', '', 'important');
        } else {
            row.style.setProperty('display', 'none', 'important');
        }
    });
}

function exportTableToCSV(filename) {
    const rows = document.querySelectorAll('#complaintsTable tr');
    let csv = [];
    for (let i = 0; i < rows.length; i++) {
        if (rows[i].style.display !== 'none' && !rows[i].classList.contains('modal')) {
            let row = [], cols = rows[i].querySelectorAll('td, th');
            for (let j = 0; j < cols.length - 1; j++) {
                let data = cols[j].innerText.replace(/(\r\n|\n|\r)/gm, ' ').replace(/"/g, '""');
                row.push('"' + data + '"');
            }
            csv.push(row.join(','));
        }
    }
    const csvFile = new Blob([csv.join('\n')], {type: "text/csv"});
    const downloadLink = document.createElement("a");
    downloadLink.download = filename;
    downloadLink.href = window.URL.createObjectURL(csvFile);
    downloadLink.style.display = "none";
    document.body.appendChild(downloadLink);
    downloadLink.click();
}

async function deleteFeedback(type, id) {
    if (!confirm('Are you sure you want to delete this feedback?')) return;
    const res = await fetch('/admin/feedback/delete', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ type: type, id: parseInt(id) })
    });
    if ((await res.json()).success) {
        location.reload();
    } else {
        alert('Failed to delete.');
    }
}

document.addEventListener('DOMContentLoaded', function() {
    function closeAllMenus() {
        document.querySelectorAll('.attendance-menu.show').forEach(m => m.classList.remove('show'));
    }
    document.querySelectorAll('.mark-toggle-btn').forEach(btn => {
        btn.addEventListener('click', function(e) {
            e.stopPropagation();
            const menu = this.closest('.attendance-actions').querySelector('.attendance-menu');
            const isOpen = menu.classList.contains('show');
            closeAllMenus();
            if (!isOpen) menu.classList.add('show');
        });
    });
    document.addEventListener('click', closeAllMenus);
    document.querySelectorAll('.attendance-menu').forEach(m => m.addEventListener('click', e => e.stopPropagation()));

    document.querySelectorAll('.complaint-status-btn').forEach(btn => {
        btn.addEventListener('click', async function(e) {
            e.stopPropagation();
            closeAllMenus();
            const id = this.dataset.id;
            const status = this.dataset.status;
            const res = await fetch('/complaints/update', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ complaint_id: parseInt(id), status: status })
            });
            const data = await res.json();
            if (data.success) {
                const cell = document.querySelector(`.complaint-status-cell[data-complaint-id="${id}"]`);
                const display = cell.querySelector('.complaint-status-display');
                const badges = {
                    'Pending': '<span class="status-badge status-none" style="font-size:0.7rem;">Pending</span>',
                    'Planning': '<span class="status-badge status-leave" style="font-size:0.7rem;">Planning</span>',
                    'Solved': '<span class="status-badge status-present" style="font-size:0.7rem;">Solved</span>'
                };
                display.innerHTML = badges[status];
            }
        });
    });
});

