#!/usr/bin/env node
/**
 * Load an original and rebuilt .sb3 in the official Scratch VM (scratch-vm) and compare runtime state.
 *
 * Usage:
 *   npm install scratch-vm        (in a scratch/temp folder, or repo root with NODE_PATH set)
 *   node tools/verify_with_scratch_vm.js "Incredibox - Sprunki.sb3" build/rebuilt.sb3 verification/
 *
 * Writes <outDir>/scratch-vm-load-test.json and exits 0 only when both archives load and match.
 * Note: In Node without browser asset storage, Scratch VM logs warnings that it cannot decode costume/sound
 * assets. Both archives receive identical treatment; block IDs, targets, costumes/sounds metadata counts,
 * variables, and monitor records are compared directly. Asset payload bytes are verified separately by
 * tools/build_sb3.py --verify.
 */

'use strict';

const fs = require('fs');
const path = require('path');

// Keep logs clean; write results via fs.
console.log = () => {};
console.warn = () => {};
console.error = () => {};

const ScratchVM = require('scratch-vm');
const VM = ScratchVM.default || ScratchVM;

async function inspectArchive(label, file, expectedTargetIds) {
  const vm = new VM();
  const buf = fs.readFileSync(file);
  const ab = buf.buffer.slice(buf.byteOffset, buf.byteOffset + buf.byteLength);
  await vm.loadProject(ab);

  const rt = vm.runtime;
  const targets = rt.targets;
  const perTarget = [];
  let totalVmInternalBlocks = 0;
  let costumes = 0;
  let sounds = 0;

  for (const t of targets) {
    const bc = Object.keys(t.blocks._blocks || {}).length;
    const cc = (t.sprite && t.sprite.costumes || []).length;
    const sc = (t.sprite && t.sprite.sounds || []).length;
    totalVmInternalBlocks += bc;
    costumes += cc;
    sounds += sc;
    const vmIds = new Set(Object.keys(t.blocks._blocks || {}));
    const expected = expectedTargetIds ? expectedTargetIds[perTarget.length] : [];
    const presentCount = expected.filter(id => vmIds.has(id)).length;
    perTarget.push({
      sourceJsonBlockIdsPresent: presentCount,
      sourceJsonBlockCount: expected.length,
      name: t.getName(),
      isStage: !!t.isStage,
      internalBlocks: bc,
      costumes: cc,
      sounds: sc,
      variableEntries: Object.keys(t.variables || {}).length,
    });
  }

  const stage = targets.find(t => t.isStage);
  const stageVarTypes = {};
  for (const v of Object.values((stage && stage.variables) || {})) {
    const ty = v.type || 'scalar';
    stageVarTypes[ty] = (stageVarTypes[ty] || 0) + 1;
  }

  const ms = rt._monitorState;
  const monitorCount = ms && typeof ms.size === 'number' ? ms.size : Object.keys(ms || {}).length;

  // Verify every JSON block ID survived VM deserialization.
  return {
    label,
    targetCount: targets.length,
    internalVmBlockCount: totalVmInternalBlocks,
    costumeEntries: costumes,
    soundEntries: sounds,
    stageVariableEntriesByType: stageVarTypes,
    monitorRecordsLoaded: monitorCount,
    perTarget,
  };
}

function checkOriginalBlockIdsSurvive(file) {
  // Extract project.json block IDs using Python's zipfile via child_process (stdlib, no npm zip dep needed).
  const {execFileSync} = require('child_process');
  const out = execFileSync('python3', [
    '-c',
    'import json,sys,zipfile; z=zipfile.ZipFile(sys.argv[1]); p=json.loads(z.read("project.json")); print(json.dumps([list(t["blocks"].keys()) for t in p["targets"]]))',
    file,
  ], {encoding: 'utf8', maxBuffer: 64 * 1024 * 1024});
  return JSON.parse(out);
}

(async () => {
  const origFile = process.argv[2];
  const rebFile = process.argv[3];
  const outDir = process.argv[4] || 'verification';
  if (!origFile || !rebFile) {
    process.stdout.write('Usage: node tools/verify_with_scratch_vm.js <original.sb3> <rebuilt.sb3> [outDir]\n');
    process.exit(2);
  }

  const timeoutMs = 120000;
  const origIds = checkOriginalBlockIdsSurvive(origFile);
  const rebIds = checkOriginalBlockIdsSurvive(rebFile);
  const timeout = new Promise((_, rej) => setTimeout(() => rej(new Error('VM load timed out')), timeoutMs));
  const orig = await Promise.race([inspectArchive('original', origFile, origIds), timeout]);
  const reb = await Promise.race([inspectArchive('rebuilt', rebFile, rebIds), timeout]);

  const sameSourceBlockIds = JSON.stringify(origIds) === JSON.stringify(rebIds);

  const comparableOrig = JSON.stringify({...orig, label: 'x'});
  const comparableReb = JSON.stringify({...reb, label: 'x'});
  const runtimeStateIdentical = comparableOrig === comparableReb;

  const allIdsPresent = orig.perTarget.every(x => x.sourceJsonBlockIdsPresent === x.sourceJsonBlockCount) &&
                        reb.perTarget.every(x => x.sourceJsonBlockIdsPresent === x.sourceJsonBlockCount);
  const passed = runtimeStateIdentical && sameSourceBlockIds && allIdsPresent && orig.targetCount === 46;
  const report = {
    passed,
    runtimeStateIdentical,
    sameSourceBlockIds,
    allSourceJsonBlockIdsPresentInVM: allIdsPresent,
    note: 'Node test without browser asset storage; asset payload SHA-256 equality is proven separately by tools/build_sb3.py --verify.',
    original: orig,
    rebuilt: reb,
  };

  fs.mkdirSync(outDir, {recursive: true});
  fs.writeFileSync(path.join(outDir, 'scratch-vm-load-test.json'), JSON.stringify(report, null, 2) + '\n');
  process.stdout.write(JSON.stringify({
    passed,
    targetCount: orig.targetCount,
    internalVmBlockCount: orig.internalVmBlockCount,
    monitorRecordsLoaded: orig.monitorRecordsLoaded,
    costumeEntries: orig.costumeEntries,
    soundEntries: orig.soundEntries,
  }, null, 2) + '\n');
  process.exit(passed ? 0 : 1);
})().catch(err => {
  process.stderr.write(String((err && err.stack) || err) + '\n');
  process.exit(2);
});
