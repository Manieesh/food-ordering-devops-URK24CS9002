const express=require('express');const cors=require('cors');const {createProxyMiddleware}=require('http-proxy-middleware');const app=express();app.use(cors());
const services={users:5001,restaurants:5002,menu:5003,cart:5004,orders:5005,payments:5006,tracking:5007,deliveries:5008};
app.get('/health',(req,res)=>res.json({status:'ok',service:'api-gateway',routes:Object.keys(services)}));
for(const [name,port] of Object.entries(services)){app.use('/api/'+name,createProxyMiddleware({target:`http://localhost:${port}`,changeOrigin:true, pathRewrite:{['^/api/'+name]: ''},on:{error:(err,req,res)=>{if(!res.headersSent)res.status(502).json({error:`${name} service unavailable`,detail:err.message})}}}));}
app.listen(5000,()=>console.log('FoodExpress API Gateway listening on http://localhost:5000'));
