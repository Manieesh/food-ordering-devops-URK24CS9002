let currentUser = null;
let authMode = "login";
const $ = (s) => document.querySelector(s);
const money = (n) => "₹" + Number(n).toFixed(2);
async function api(url, options={}) {
  const response = await fetch(url, {headers:{"Content-Type":"application/json"}, ...options});
  const data = await response.json();
  if (!response.ok) throw new Error(data.error || "Something went wrong");
  return data;
}
function message(text, error=false) { $("#authMessage").textContent=text; $("#authMessage").className="message "+(error?"error":""); }
function setMode(mode) {
  authMode=mode; document.querySelectorAll(".tab").forEach(b=>b.classList.toggle("active",b.dataset.tab===mode));
  $("#nameField").classList.toggle("hidden",mode!=="register");
}
document.querySelectorAll(".tab").forEach(b=>b.addEventListener("click",()=>setMode(b.dataset.tab)));
$("#authButton").addEventListener("click",()=>$("#authPanel").scrollIntoView({behavior:"smooth"}));
$("#logoutButton").addEventListener("click",async()=>{await api("/api/logout",{method:"POST"});currentUser=null;await refresh();});
$("#authForm").addEventListener("submit",async e=>{
  e.preventDefault();const data=Object.fromEntries(new FormData(e.target));
  try {const result=await api(authMode==="login"?"/api/login":"/api/register",{method:"POST",body:JSON.stringify(data)});currentUser=result.user;message(result.message);e.target.reset();await refresh();}
  catch(err){message(err.message,true);}
});
async function loadMenu(){
  const items=await api("/api/menu");
  $("#menuGrid").innerHTML=items.map((x,i)=>`<article class="food-card"><div class="food-emoji">${["🍔","🌯","🍕","🍟","🥤"][i%5]}</div><div class="food-info"><span class="category">${x.category}</span><h3>${x.name}</h3><p>${x.description}</p><div class="food-bottom"><strong>${money(x.price)}</strong><button class="add-button" data-id="${x.id}">+ Add</button></div></div></article>`).join("");
  document.querySelectorAll(".add-button").forEach(b=>b.addEventListener("click",()=>addItem(Number(b.dataset.id))));
}
async function addItem(id){if(!currentUser){message("Please log in before adding items.",true);$("#authPanel").scrollIntoView({behavior:"smooth"});return;}try{await api("/api/cart",{method:"POST",body:JSON.stringify({menu_item_id:id,quantity:1})});await loadCart();}catch(e){alert(e.message);}}
async function loadCart(){
  if(!currentUser){$("#cartList").textContent="Log in to manage your cart.";$("#cartTotal").textContent="Total: ₹0.00";return;}
  const cart=await api("/api/cart");
  $("#cartList").innerHTML=cart.items.length?cart.items.map(x=>`<div class="cart-row"><div><strong>${x.name}</strong><small>${money(x.price)} each</small></div><div class="quantity"><button data-dec="${x.id}">−</button><span>${x.quantity}</span><button data-inc="${x.id}">+</button><button class="remove" data-remove="${x.id}">×</button></div><strong>${money(x.subtotal)}</strong></div>`).join(""):'<p class="muted">Your cart is empty. Add something delicious!</p>';
  $("#cartTotal").textContent="Total: "+money(cart.total);
  document.querySelectorAll("[data-dec],[data-inc]").forEach(b=>b.addEventListener("click",()=>changeQty(Number(b.dataset.dec||b.dataset.inc),b.dataset.dec?-1:1)));
  document.querySelectorAll("[data-remove]").forEach(b=>b.addEventListener("click",()=>removeItem(Number(b.dataset.remove))));
}
async function changeQty(id,delta){const cart=await api("/api/cart");const row=cart.items.find(x=>x.id===id);await api("/api/cart/"+id,{method:"PATCH",body:JSON.stringify({quantity:row.quantity+delta})});await loadCart();}
async function removeItem(id){await api("/api/cart/"+id,{method:"DELETE"});await loadCart();}
$("#checkoutButton").addEventListener("click",async()=>{if(!currentUser){alert("Please log in first.");return;}try{const result=await api("/api/checkout",{method:"POST",body:JSON.stringify({address:"Demo delivery address"})});alert(`Order #${result.order_id} placed! Simulated payment: ${result.payment_status}`);await refresh();}catch(e){alert(e.message);}});
async function loadOrders(){
  if(!currentUser){$("#ordersList").innerHTML='<div class="panel">Log in to see your orders.</div>';return;}
  const orders=await api("/api/orders");
  $("#ordersList").innerHTML=orders.length?orders.map(o=>`<article class="order-card"><div class="order-top"><strong>Order #${o.id}</strong><span class="status">${o.status.replaceAll("_"," ")}</span></div><p>${o.items.map(i=>i.name+" × "+i.quantity).join(", ")}</p><div class="order-bottom"><span>${o.created_at}</span><strong>${money(o.total)}</strong></div><small>Payment: ${o.payment_status} · Delivery: ${o.delivery_status}</small></article>`).join(""):'<div class="panel">No orders yet. Place your first order!</div>';
}
async function refresh(){
  const result=await api("/api/me");currentUser=result.user;
  $("#authButton").classList.toggle("hidden",!!currentUser);$("#logoutButton").classList.toggle("hidden",!currentUser);
  if(currentUser){$("#authPanel").innerHTML=`<p class="eyebrow">ACCOUNT</p><h2>Welcome, ${currentUser.name}</h2><p class="muted">${currentUser.email}</p><p>Your account is ready. Browse the menu and place an order.</p>`;}
  else if(!$("#authForm")) location.reload();
  await loadCart();await loadOrders();
}
(async()=>{try{await loadMenu();await refresh();}catch(e){console.error(e);}})();
