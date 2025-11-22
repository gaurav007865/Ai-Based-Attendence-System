function startScan() {
    fetch("http://127.0.0.1:5000/scan")
        .then(res => res.json())
        .then(data => {
            alert("Attendance: " + data.name);
        })
        .catch(err => {
            console.error(err);
            alert("Error: Cannot reach backend");
        });
}
