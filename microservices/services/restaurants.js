const express=require('express');const app=express();app.use(express.json());app.get('/health',(q,s)=>s.json({service:'restaurants',status:'ok'}));app.get('/',(q,s)=>s.json([{id:'R101',name:'FoodExpress Kitchen',cuisine:'Multi-cuisine',rating:4.6}]));
const port=5002;app.listen(port,()=>console.log('restaurants service listening on '+port));
