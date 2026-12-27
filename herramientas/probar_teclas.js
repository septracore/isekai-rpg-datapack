const assert = require("node:assert/strict")
const fs = require("node:fs")
const path = require("node:path")
const vm = require("node:vm")
const html = fs.readFileSync(path.join(__dirname,"../cliente/Teclas.html"),"utf8")
const ordenar = vm.runInNewContext(html.slice(html.indexOf("function ordenar"),html.indexOf("document.querySelector"))+"\nordenar")
assert.throws(()=>ordenar("lang:es_mx"),/no incluye teclas/)
for(const n of [0,15,50,80]){
  const inicio=["lang:es_mx","key_key.sprint:key.keyboard.left.control","key_key.attack:key.mouse.left",
    "key_key.sophisticatedbackpacks.open_backpack:key.keyboard.unknown","key_key.otro:key.keyboard.b",
    "key_key.spell.cast:key.mouse.left","key_key.map:key.keyboard.m"]
  const raw=inicio.concat(Array.from({length:n},(_,i)=>"key_key.mod."+i+":key.keyboard.unknown")).join("\n")
  const out=ordenar(raw).texto
  assert.equal(ordenar(out).texto,out)
  assert(out.includes("open_backpack:key.keyboard.b"))
  assert(out.startsWith(inicio.slice(0,3).join("\n")))
  assert(!out.includes("keyboard.unknown"))
  const keys=out.split("\n").slice(1).map(l=>l.slice(l.indexOf(":")+1))
  assert.equal(keys.length,new Set(keys).size)
}
console.log("Teclas: cinco escenarios correctos")
