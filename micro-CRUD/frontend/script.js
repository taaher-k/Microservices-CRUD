function addUser() {
  const name = uname.value;
  const email = uemail.value;

  fetch(`http://localhost:8001/users?name=${name}&email=${email}`, {
    method: "POST"
  }).then(() => loadUsers());
}

function loadUsers() {
  fetch("http://localhost:8001/users")
    .then(res => res.json())
    .then(data => {
      users.innerHTML = "";
      data.forEach(u => {
        users.innerHTML += `<li>${u[1]} - ${u[2]}</li>`;
      });
    });
}

function addProduct() {
  const name = pname.value;
  const price = pprice.value;

  fetch(`http://localhost:8002/products?name=${name}&price=${price}`, {
    method: "POST"
  }).then(() => loadProducts());
}

function loadProducts() {
  fetch("http://localhost:8002/products")
    .then(res => res.json())
    .then(data => {
      products.innerHTML = "";
      data.forEach(p => {
        products.innerHTML += `<li>${p[1]} - ₹${p[2]}</li>`;
      });
    });
}

loadUsers();
loadProducts();
