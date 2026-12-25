
const API = "http://127.0.0.1:5000/api";

// Chart configuration
function createChart(canvasId, label, color) {

    return new Chart(
        document.getElementById(canvasId),
        {
            type: "line",

            data: {
                labels: [],
                datasets: [{
                    label: label,
                    data: [],
                    borderColor: color,
                    backgroundColor: color + "22",
                    fill: true,
                    tension: 0.3,
                    pointRadius: 2
                }]
            },

            options: {
                responsive: true,
                maintainAspectRatio: false,

                animation: false,

                plugins: {
                    legend: {
                        labels: {
                            color: "#e5e7eb"
                        }
                    }
                },

                scales: {
                    x: {
                        ticks: { color: "#94a3b8" },
                        grid: { color: "#334155" }
                    },

                    y: {
                        ticks: { color: "#94a3b8" },
                        grid: { color: "#334155" }
                    }
                }
            }
        }
    );
}


// Create four charts

const tempChart = createChart(
    "temperatureChart", "Temperature", "#38bdf8"
);

const vibrationChart = createChart(
    "vibrationChart", "Vibration", "#a78bfa"
);

const rpmChart = createChart(
    "rpmChart", "RPM", "#4ade80"
);

const currentChart = createChart(
    "currentChart", "Current", "#fbbf24"
);


// Update chart data

function updateChart(chart, readings, field) {

    const ordered = [...readings].reverse();

    chart.data.labels = ordered.map(item =>
        new Date(item.timestamp).toLocaleTimeString()
    );

    chart.data.datasets[0].data = ordered.map(item =>
        item[field]
    );

    chart.update("none");
}


// Safe text insertion

function setText(id, value) {
    document.getElementById(id).textContent = value;
}


// Update machine overview

function updateMachineDetails(readings, faults) {

    if (readings.length === 0) return;

    // Latest record for each machine
    const latestByMachine = new Map();

    for (const reading of readings) {

        if (!latestByMachine.has(reading.machine_id)) {
            latestByMachine.set(reading.machine_id, reading);
        }
    }

    const machines = [...latestByMachine.values()];

    const activeFaults = faults.filter(
        fault => fault.status === "ACTIVE"
    );

    setText("totalMachines", machines.length);

    setText("operatingMachines", machines.length);

    setText("activeFaults", activeFaults.length);

    setText(
        "systemStatus",
        activeFaults.length > 0 ? "WARNING" : "NORMAL"
    );

    // Display the first machine
    const machine = machines[0];

    setText("machineId", machine.machine_id);

    setText(
        "temperature",
        machine.temperature.toFixed(2) + " °C"
    );

    setText(
        "vibration",
        machine.vibration.toFixed(2) + " mm/s"
    );

    setText(
        "rpm",
        machine.rpm.toFixed(0) + " RPM"
    );

    setText(
        "current",
        machine.current.toFixed(2) + " A"
    );
}


// Display fault history

function updateFaultTable(faults) {

    const table = document.getElementById("faultTable");

    if (faults.length === 0) {

        table.innerHTML =
            '<tr><td colspan="6">No fault records found</td></tr>';

        return;
    }

    table.innerHTML = faults.map(fault => {

        const severityClass =
            fault.severity === "HIGH"
                ? "severity-high"
                : "severity-medium";

        const statusClass =
            fault.status === "ACTIVE"
                ? "status-active"
                : "status-resolved";

        const time = new Date(
            fault.created_at
        ).toLocaleString();

        return `
            <tr>
                <td>${escapeHTML(fault.machine_id)}</td>

                <td>${escapeHTML(fault.fault_type)}</td>

                <td>${escapeHTML(fault.description)}</td>

                <td class="${severityClass}">
                    ${escapeHTML(fault.severity)}
                </td>

                <td class="${statusClass}">
                    ${escapeHTML(fault.status)}
                </td>

                <td>${escapeHTML(time)}</td>
            </tr>
        `;

    }).join("");
}


// Prevent HTML injection in fault records

function escapeHTML(value) {

    return String(value).replace(/[&<>"']/g, char => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[char]);
}


// Fetch backend data

async function refreshDashboard() {

    try {

        const [readingResponse, faultResponse] =
            await Promise.all([
                fetch(`${API}/readings`),
                fetch(`${API}/faults`)
            ]);

        if (!readingResponse.ok || !faultResponse.ok) {
            throw new Error("API request failed");
        }

        const readings = await readingResponse.json();

        const faults = await faultResponse.json();

        if (!Array.isArray(readings) ||
            !Array.isArray(faults)) {
            throw new Error("Invalid API response");
        }

        // Update all dashboard components

        updateMachineDetails(readings, faults);

        updateFaultTable(faults);

        updateChart(tempChart, readings, "temperature");

        updateChart(vibrationChart, readings, "vibration");

        updateChart(rpmChart, readings, "rpm");

        updateChart(currentChart, readings, "current");

    }

    catch (error) {

        console.error("Dashboard error:", error);

        setText("systemStatus", "OFFLINE");
    }
}


// Initial data loading

refreshDashboard();

// Refresh every 2 seconds

setInterval(refreshDashboard, 2000);
