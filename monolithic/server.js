const express = require('express');
const path = require('path');
const app = express();
app.use(express.json());
app.use(express.static(path.join(__dirname, 'public')));
const db = {
  restaurants:[{id:'R101',name:'FoodExpress Kitchen',cuisine:'Multi-cuisine',rating:4.6}],
  menu:[{id:'M101',restaurantId:'R101',name:'Classic Burger',price:149,category:'Burgers'},{id:'M102',restaurantId:'R101',name:'Paneer Wrap',price:129,category:'Wraps'},{id:'M103',restaurantId:'R101',name:'Veg Pizza',price:219,category:'Pizza'}],
  users:[{id:'U100',name:'Demo Customer',email:'demo@foodexpress.test'}], carts:[],orders:[],payments:[],deliveries:[]
};
const id=(prefix)=>prefix+String(Date.now()).slice(-7);
app.get('/api/health',(req,res)=>res.json({status:'ok',architecture:'monolithic',modules:['users','restaurants','menu','cart','orders','payments','delivery']}));
app.get('/api/restaurants',(req,res)=>res.json(db.restaurants));
app.get('/api/menu',(req,res)=>res.json(db.menu));
app.get('/api/users',(req,res)=>res.json(db.users));
app.post('/api/cart',(req,res)=>{const {userId='U100',itemId,quantity=1}=req.body;const item=db.menu.find(x=>x.id===itemId);if(!item)return res.status(404).json({error:'Menu item not found'});let cart=db.carts.find(x=>x.userId===userId);if(!cart){cart={id:id('C'),userId,items:[]};db.carts.push(cart)}const line=cart.items.find(x=>x.itemId===itemId);if(line)line.quantity+=Math.max(1,Number(quantity));else cart.items.push({itemId,name:item.name,price:item.price,quantity:Math.max(1,Number(quantity))});res.status(201).json(cart)});
app.get('/api/cart/:userId',(req,res)=>res.json(db.carts.find(x=>x.userId===req.params.userId)||{userId:req.params.userId,items:[]}));
app.post('/api/orders',(req,res)=>{const {customerId='U100',items=[],total}=req.body;if(!Array.isArray(items)||!items.length)return res.status(400).json({error:'Order requires at least one item'});const computed=items.reduce((s,x)=>s+(Number(x.price)||0)*(Number(x.quantity)||1),0);const order={id:id('O'),customerId,items,status:'PLACED',total:Number(total)||computed,createdAt:new Date().toISOString()};db.orders.push(order);db.deliveries.push({id:id('D'),orderId:order.id,status:'PREPARING'});res.status(201).json(order)});
app.get('/api/orders',(req,res)=>res.json(db.orders));
app.patch('/api/orders/:id/status',(req,res)=>{const order=db.orders.find(x=>x.id===req.params.id);if(!order)return res.status(404).json({error:'Order not found'});order.status=req.body.status||order.status;res.json(order)});
app.post('/api/payments',(req,res)=>{const payment={id:id('P'),orderId:req.body.orderId,amount:req.body.amount,status:'SIMULATED_SUCCESS',provider:'DEMO'};db.payments.push(payment);res.status(201).json(payment)});
app.get('/api/deliveries',(req,res)=>res.json(db.deliveries));
app.listen(3000,()=>console.log('FoodExpress monolith running at http://localhost:3000'));
