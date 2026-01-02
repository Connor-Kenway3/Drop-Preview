document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("allocationForm");
  form.addEventListener("submit", async function (e) {
    e.preventDefault();

    const formData = new FormData(form);

    try {
      const response = await fetch("/allocation", {
        method: "POST",
        body: formData,
      });

      if (!response.ok) {
        throw new Error("Request failed");
      }

      const data = await response.json();

      const totalElem = document.getElementById("finalAllocation");

      if (data.allocation == 0) {
        totalElem.textContent = "No Allocations Found";
        totalElem.style.color = "red";
        totalElem.style.fontSize = "1.1rem";
      } else if (data.allocation === null) {
        totalElem.textContent = "Allocation not uploaded yet";
        totalElem.style.color = "orange";
        totalElem.style.fontSize = "1.2rem";
      } else {
        totalElem.textContent = typeof data.allocation === "number"
          ? data.allocation.toFixed(2)
          : data.allocation;
        totalElem.style.color = ""; // Reset in case of previous red style
        totalElem.style.fontSize = "2.5rem"; // Or your desired default
      }

      document.getElementById("result").style.display = "flex";
    } catch (error) {
      alert("Error fetching allocation.");
      console.error(error);
    }
  });

  // Check Contracts Button
  const checkContractsBtn = document.getElementById("checkContracts");

  checkContractsBtn.addEventListener("click", async () => {
    const project = form.project.value; // Only get the selected option
    if (!project) {
      alert("Please select a project first.");
      return;
    }

    try {
      const response = await fetch("/contracts", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ project }),
      });

      if (!response.ok) throw new Error("Request failed");

      const data = await response.json();

      // Show popup with contract data
      function formatData(obj) {
        let html = "";
        for (const [key, value] of Object.entries(obj)) {
          html += `<div><strong>${key}:</strong> ${value}</div><br/>`;
        }
        return html;
      }

      // Show modal
      const modal = document.getElementById("contractsModal");
      const modalText = document.getElementById("contractsText");
      modalText.innerHTML = formatData(data);
      modal.style.display = "block";
    } catch (error) {
      alert("Error fetching contracts.");
      console.error(error);
    }
  });

  // Modal close button
  const closeBtn = document.querySelector("#contractsModal .close");
  closeBtn.addEventListener("click", () => {
    document.getElementById("contractsModal").style.display = "none";
  });

  // Close modal if clicking outside content
  window.addEventListener("click", (e) => {
    const modal = document.getElementById("contractsModal");
    if (e.target === modal) modal.style.display = "none";
  });

});
