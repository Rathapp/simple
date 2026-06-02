new DataTable("#example");

const deleteModal = document.getElementById("confirmModal");

deleteModal.addEventListener("show.bs.modal", function (event) {
  let button = event.relatedTarget;
  let id = button.getAttribute("data-id");
  document.getElementById("deleteBtn").href = "/emp/empdelet/" + id;
});

function openEditModal(url) {
  fetch(url)
    .then((response) => response.text())
    .then((data) => {
      document.getElementById("editeModelContent").innerHTML = data;
      // console.log(data);
      var modal = new bootstrap.Modal(document.getElementById("editeempModel"));
      modal.show();
    });
}

document.addEventListener("DOMContentLoaded", function () {
  const alertElement = document.getElementById("success-alert");

  if (alertElement) {
    // Wait 3000 milliseconds (3 seconds) before closing
    setTimeout(() => {
      const bsAlert = bootstrap.Alert.getOrCreateInstance(alertElement);
      bsAlert.close();
    }, 3000);
  }
});
