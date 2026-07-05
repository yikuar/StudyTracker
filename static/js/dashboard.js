document.addEventListener("DOMContentLoaded", function () {

    const canvas = document.getElementById("studyChart");

    if (!canvas) return;

    const labels = window.chartLabels || [];
    const hours = window.chartHours || [];

    const ctx = canvas.getContext("2d");

    new Chart(ctx, {

        type: "bar",

        data: {

            labels: labels,

            datasets: [

                {
                    label: "Study Hours",

                    data: hours,

                    backgroundColor: [
                        "#4F46E5",
                        "#2563EB",
                        "#16A34A",
                        "#F59E0B",
                        "#EF4444",
                        "#8B5CF6",
                        "#06B6D4"
                    ],

                    borderRadius: 10,

                    borderWidth: 0
                }

            ]

        },

        options: {

            responsive: true,

            maintainAspectRatio: false,

            plugins: {

                legend: {

                    display: false

                },

                tooltip: {

                    callbacks: {

                        label: function(context) {

                            return context.parsed.y + " hrs";

                        }

                    }

                }

            },

            scales: {

                x: {

                    grid: {

                        display: false

                    }

                },

                y: {

                    beginAtZero: true,

                    ticks: {

                        stepSize: 2

                    }

                }

            }

        }

    });

});