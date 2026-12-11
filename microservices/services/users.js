const express=require('express');const app=express();app.use(express.json());app.get('/health',(q,s)=>s.json({service:'users',status:'ok'}));app.get('/',(q,s)=>s.json([{id:'U100',name:'Demo Customer',email:'demo@foodexpress.test'}]));app.post('/',(q,s)=>s.status(201).json({id:'U'+Date.now(),...q.body}));
const port=5001;app.listen(port,()=>console.log('users service listening on '+port));
