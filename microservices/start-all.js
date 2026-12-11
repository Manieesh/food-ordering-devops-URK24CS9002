const {spawn}=require('child_process');
const services=['users','restaurants','menu','cart','orders','payments','tracking','deliveries'];
const children=services.map(name=>spawn(process.execPath,['services/'+name+'.js'],{stdio:'inherit'}));
children.push(spawn(process.execPath,['frontend-server.js'],{stdio:'inherit'}));
function stop(){children.forEach(c=>c.kill());process.exit();}
process.on('SIGINT',stop);process.on('SIGTERM',stop);
