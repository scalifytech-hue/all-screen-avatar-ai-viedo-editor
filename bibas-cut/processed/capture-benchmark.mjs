import fs from "node:fs";
import path from "node:path";
import {createRequire} from "node:module";
const modules = path.resolve("processed/npm-cache/_npx/d0df4cb311cbe1be/node_modules");
const require = createRequire(path.join(modules,"hyperframes/package.json"));
const puppeteer = require("puppeteer-core");
const browser = await puppeteer.launch({headless:true, executablePath:process.argv[2],args:["--no-sandbox","--disable-gpu"]});
try {
 const page = await browser.newPage();
 await page.setViewport({width:1280,height:860,deviceScaleFactor:1});
 await page.goto("https://github.com/liamrjohnston/leadzilla",{waitUntil:"domcontentloaded", timeout:35000});
 await page.evaluate(() => {
   document.documentElement.setAttribute("data-color-mode","dark");
   document.documentElement.setAttribute("data-dark-theme","dark");
 });
 const element = await page.evaluateHandle(() => [...document.querySelectorAll("article pre")].find(node => node.textContent.includes("$0.0078") && node.textContent.includes("$1.50")));
 const block = element.asElement();
 if (!block) throw new Error("The README benchmark block was not found.");
 await block.screenshot({path:"bibas-cut/assets/benchmark-proof.png"});
} finally {await browser.close();}

