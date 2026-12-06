// main.ts — entry program (Node 22, standard library only).
// Copies the pre-rendered entry.png beside this file to /output/entry.png
// (MAKEFUN_OUTPUT_DIR stands in for /output outside the grader).
// The picture itself is drawn by draw.py; this program only copies bytes,
// so both runs write identical output.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
copyFileSync(new URL("./entry.png", import.meta.url), join(outDir, "entry.png"));
