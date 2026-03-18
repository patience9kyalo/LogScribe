fetch('/api/data')
    .then(response => response.json())
    .then(data => {
        new Chart(document.getElementById('logLevelChart'), {
            type: 'pie',
            data: {
                labels: Object.keys(data.status_counts),
                datasets: [{
                    data: Object.values(data.status_counts),
                    backgroundColor: ['#FF6384', '#36A2EB', '#FFCE56', '#4BC0C0', '#9966FF']
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        position: 'top',
                    },
                    title: {
                        display: true,
                        text: 'Log Level Distribution'
                    }
                }
            }
        });

        new Chart(document.getElementById('logsOverTimeChart'), {
            type: 'line',
            data: {
                labels: Object.keys(data.logs_over_time_data),
                datasets: [{
                    label: 'Number of Logs',
                    data: Object.values(data.logs_over_time_data),
                    borderColor: 'rgb(75, 192, 192)',
                    backgroundColor: 'rgba(75, 192, 192, 0.2)',
                    fill: true,
                    tension: 0.1
                }]
            },
            
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        position: 'top',
                    },
                    title: {
                        display: true,
                        text: 'Logs Over Time'
                    }
                },
                scales: {
                    x: {
                       display: true,
                          title: {
                            display: true,
                            text: 'Time'
                          }
                    }
                }
            }
        });
    })