async function fetchData() {
    const response = await fetch('/api/latest');
    const data = await response.json();

    document.getElementById("heartRate").innerText = `${data.heart_rate} bpm`;
    document.getElementById("spo2").innerText = `${data.spo2} %`;
    document.getElementById("temperature").innerText = `${data.temperature} °C`;
    document.getElementById("muscleActivity").innerText = `${data.muscle_activity} %`;
    document.getElementById("battery").innerText = `${data.battery} %`;
    document.getElementById("timestamp").innerText = data.timestamp;
}

// Fetch data every 3 seconds
setInterval(fetchData, 3000);
fetchData();
