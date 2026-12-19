(() => {
  "use strict";

  const WIDTH = 960;
  const HEIGHT = 540;
  const canvas = document.getElementById("game");
  const ctx = canvas.getContext("2d", { alpha: false });
  const $ = (id) => document.getElementById(id);
  const ui = {
    hud: $("hud"), intro: $("intro"), pause: $("pauseScreen"), outcome: $("outcome"),
    start: $("startButton"), resume: $("resumeButton"), restart: $("restartButton"),
    again: $("againButton"), pauseButton: $("pauseButton"), sound: $("soundToggle"),
    objective: $("objective"), shardCount: $("shardCount"), health: $("healthRow"),
    progress: $("progressFill"), prompt: $("beaconPrompt"), mobile: $("mobileControls"),
    mobileInteract: $("mobileInteract"), dashReady: $("dashReady"), pulseReady: $("pulseReady"),
    outcomeKicker: $("outcomeKicker"), outcomeTitle: $("outcomeTitle"), outcomeCopy: $("outcomeCopy"),
    finalTime: $("finalTime"), finalEchoes: $("finalEchoes")
  };

  const keys = new Set();
  const touchKeys = new Set();
  const shards = [
    { x: 300, y: 270, collected: false, phase: 0.2 },
    { x: 500, y: 270, collected: false, phase: 1.8 },
    { x: 700, y: 270, collected: false, phase: 3.4 }
  ];
  const enemies = [
    { x: 390, y: 155, homeX: 390, homeY: 155, phase: 0.4, stunned: 0 },
    { x: 600, y: 385, homeX: 600, homeY: 385, phase: 2.1, stunned: 0 },
    { x: 770, y: 150, homeX: 770, homeY: 150, phase: 4.2, stunned: 0 }
  ];
  const player = { x: 140, y: 270, radius: 12, hearts: 3, invulnerable: 0, dashCooldown: 0, pulseCooldown: 0, facingX: 1, facingY: 0 };
  const beacon = { x: 850, y: 270, active: false };
  const state = { mode: "intro", time: 0, elapsed: 0, pulseFlash: 0, messageTime: 0, message: "", reducedMotion: window.matchMedia("(prefers-reduced-motion: reduce)").matches };
  let lastFrame = 0;
  let audioContext = null;
  let masterGain = null;
  let soundEnabled = true;
  let soundStarted = false;

  const stars = Array.from({ length: 95 }, (_, i) => ({
    x: (i * 127.7 + 29) % WIDTH,
    y: (i * 71.3 + 11) % 230,
    r: 0.45 + ((i * 13) % 10) / 10,
    phase: i * 0.71
  }));

  const clamp = (value, min, max) => Math.max(min, Math.min(max, value));
  const distance = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);
  const collectedCount = () => shards.filter((shard) => shard.collected).length;
  const formatTime = (seconds) => {
    const total = Math.floor(seconds);
    return String(Math.floor(total / 60)).padStart(2, "0") + ":" + String(total % 60).padStart(2, "0");
  };

  function startAudio() {
    if (!soundEnabled) return;
    const AudioCtor = window.AudioContext || window.webkitAudioContext;
    if (!AudioCtor) return;
    if (!audioContext) {
      audioContext = new AudioCtor();
      masterGain = audioContext.createGain();
      masterGain.gain.value = 0.035;
      masterGain.connect(audioContext.destination);
      const filter = audioContext.createBiquadFilter();
      filter.type = "lowpass";
      filter.frequency.value = 540;
      filter.connect(masterGain);
      [55, 82.41, 110].forEach((frequency, index) => {
        const oscillator = audioContext.createOscillator();
        const gain = audioContext.createGain();
        oscillator.type = index === 2 ? "sine" : "triangle";
        oscillator.frequency.value = frequency;
        gain.gain.value = index === 0 ? 0.28 : 0.11;
        oscillator.connect(gain);
        gain.connect(filter);
        oscillator.start();
      });
      soundStarted = true;
    }
    if (audioContext.state === "suspended") audioContext.resume();
  }

  function tone(frequency, duration, volume, type) {
    if (!soundEnabled || !audioContext || !masterGain) return;
    const oscillator = audioContext.createOscillator();
    const gain = audioContext.createGain();
    const now = audioContext.currentTime;
    oscillator.type = type || "sine";
    oscillator.frequency.setValueAtTime(frequency, now);
    oscillator.frequency.exponentialRampToValueAtTime(Math.max(30, frequency * 0.72), now + duration);
    gain.gain.setValueAtTime(0.0001, now);
    gain.gain.exponentialRampToValueAtTime(volume || 0.13, now + 0.025);
    gain.gain.exponentialRampToValueAtTime(0.0001, now + duration);
    oscillator.connect(gain);
    gain.connect(masterGain);
    oscillator.start(now);
    oscillator.stop(now + duration + 0.04);
  }

  function setMessage(message, duration) {
    state.message = message;
    state.messageTime = duration || 1.8;
  }

  function resetWorld() {
    player.x = 140;
    player.y = 270;
    player.hearts = 3;
    player.invulnerable = 0;
    player.dashCooldown = 0;
    player.pulseCooldown = 0;
    player.facingX = 1;
    player.facingY = 0;
    shards.forEach((shard) => { shard.collected = false; });
    enemies.forEach((enemy) => { enemy.stunned = 0; });
    beacon.active = false;
    state.time = 0;
    state.elapsed = 0;
    state.pulseFlash = 0;
    state.message = "";
    state.messageTime = 0;
    keys.clear();
    touchKeys.clear();
  }

  function beginJourney() {
    resetWorld();
    startAudio();
    state.mode = "playing";
    ui.intro.hidden = true;
    ui.pause.hidden = true;
    ui.outcome.hidden = true;
    ui.hud.hidden = false;
    ui.mobile.hidden = false;
    ui.pauseButton.hidden = false;
    updateHud();
  }

  function pauseJourney() {
    if (state.mode !== "playing") return;
    state.mode = "paused";
    ui.pause.hidden = false;
    ui.pauseButton.hidden = true;
    keys.clear();
    touchKeys.clear();
  }

  function resumeJourney() {
    if (state.mode !== "paused") return;
    state.mode = "playing";
    ui.pause.hidden = true;
    ui.pauseButton.hidden = false;
    lastFrame = 0;
    startAudio();
  }

  function finishJourney(won) {
    state.mode = won ? "won" : "lost";
    ui.outcome.hidden = false;
    ui.pause.hidden = true;
    ui.pauseButton.hidden = true;
    ui.mobile.hidden = true;
    ui.outcomeKicker.textContent = won ? "THE SKY REMEMBERS" : "THE LIGHT IS FADING";
    ui.outcomeTitle.innerHTML = won ? "THE TIDE<br><em>RETURNS.</em>" : "THE LIGHT<br><em>GOES QUIET.</em>";
    ui.outcomeCopy.textContent = won ? "The old light has found its way home." : "The islands are still here. Your light can return.";
    ui.finalTime.textContent = formatTime(state.time);
    ui.finalEchoes.textContent = String(collectedCount()).padStart(2, "0") + " / 03";
    if (won) {
      tone(523.25, 0.65, 0.2, "sine");
      window.setTimeout(() => tone(659.25, 0.8, 0.15, "sine"), 180);
      window.setTimeout(() => tone(783.99, 1.1, 0.13, "sine"), 360);
    } else {
      tone(146.83, 0.9, 0.16, "triangle");
    }
  }

  function currentMovement() {
    let x = 0;
    let y = 0;
    if (keys.has("arrowleft") || keys.has("a") || touchKeys.has("left")) x -= 1;
    if (keys.has("arrowright") || keys.has("d") || touchKeys.has("right")) x += 1;
    if (keys.has("arrowup") || keys.has("w") || touchKeys.has("up")) y -= 1;
    if (keys.has("arrowdown") || keys.has("s") || touchKeys.has("down")) y += 1;
    const magnitude = Math.hypot(x, y);
    if (magnitude > 0) {
      x /= magnitude;
      y /= magnitude;
      player.facingX = x;
      player.facingY = y;
    }
    return { x, y };
  }

  function dash() {
    if (state.mode !== "playing" || player.dashCooldown > 0) return;
    const direction = currentMovement();
    const dx = direction.x || player.facingX;
    const dy = direction.y || player.facingY;
    player.x = clamp(player.x + dx * 112, 76, 900);
    player.y = clamp(player.y + dy * 112, 112, 428);
    player.dashCooldown = 1.25;
    player.invulnerable = Math.max(player.invulnerable, 0.34);
    state.pulseFlash = Math.max(state.pulseFlash, 0.14);
    tone(220, 0.22, 0.12, "triangle");
    collectNearbyShards();
    updateHud();
  }

  function lightPulse() {
    if (state.mode !== "playing" || player.pulseCooldown > 0) return;
    player.pulseCooldown = 3.2;
    state.pulseFlash = 0.48;
    enemies.forEach((enemy) => {
      if (distance(player, enemy) < 190) enemy.stunned = 2.0;
    });
    tone(392, 0.42, 0.12, "sine");
    setMessage("A quiet light travels outward.", 1.3);
    updateHud();
  }

  function interact() {
    if (state.mode !== "playing") return;
    if (collectedCount() < 3) {
      setMessage("Three echoes are waiting to be found.", 1.8);
      return;
    }
    if (distance(player, beacon) > 76) {
      setMessage("The beacon is calling from the far island.", 1.6);
      return;
    }
    beacon.active = true;
    finishJourney(true);
  }

  function collectNearbyShards() {
    shards.forEach((shard) => {
      if (!shard.collected && distance(player, shard) < 30) {
        shard.collected = true;
        tone(587.33, 0.34, 0.15, "sine");
        setMessage("An echo remembers you.", 1.4);
      }
    });
  }

  function updateHud() {
    const count = collectedCount();
    ui.shardCount.textContent = String(count);
    // Clear the old journey immediately while keeping collection feedback animated.
    ui.progress.style.transitionDuration = count === 0 ? "0s" : "";
    ui.progress.style.width = (count / 3 * 100) + "%";
    ui.objective.textContent = count < 3 ? "Find echoes · " + count + " / 3" : "Awaken beacon";
    ui.health.innerHTML = [0, 1, 2].map((index) => '<span class="' + (index < player.hearts ? "" : "empty") + '">♥</span>').join(" ");
    const nearBeacon = count === 3 && distance(player, beacon) < 76;
    ui.prompt.hidden = !nearBeacon;
    ui.mobileInteract.hidden = !nearBeacon;
    ui.dashReady.textContent = player.dashCooldown <= 0 ? "READY" : player.dashCooldown.toFixed(1) + "s";
    ui.pulseReady.textContent = player.pulseCooldown <= 0 ? "READY" : player.pulseCooldown.toFixed(1) + "s";
  }

  function update(delta) {
    if (state.mode !== "playing") return;
    const dt = Math.min(delta, 0.04);
    state.time += dt;
    player.invulnerable = Math.max(0, player.invulnerable - dt);
    player.dashCooldown = Math.max(0, player.dashCooldown - dt);
    player.pulseCooldown = Math.max(0, player.pulseCooldown - dt);
    state.pulseFlash = Math.max(0, state.pulseFlash - dt);
    state.messageTime = Math.max(0, state.messageTime - dt);

    const direction = currentMovement();
    player.x = clamp(player.x + direction.x * 205 * dt, 76, 900);
    player.y = clamp(player.y + direction.y * 175 * dt, 112, 428);

    enemies.forEach((enemy, index) => {
      enemy.stunned = Math.max(0, enemy.stunned - dt);
      if (enemy.stunned <= 0) {
        enemy.x = enemy.homeX + Math.sin(state.time * 0.72 + enemy.phase) * 28;
        enemy.y = enemy.homeY + Math.cos(state.time * 0.92 + enemy.phase) * 20;
      }
      if (player.invulnerable <= 0 && distance(player, enemy) < 22) {
        player.hearts = Math.max(0, player.hearts - 1);
        player.invulnerable = 1.1;
        const dx = player.x - enemy.x;
        const dy = player.y - enemy.y;
        const length = Math.max(1, Math.hypot(dx, dy));
        player.x = clamp(player.x + dx / length * 44, 76, 900);
        player.y = clamp(player.y + dy / length * 44, 112, 428);
        tone(110, 0.24, 0.12, "triangle");
        if (player.hearts <= 0) finishJourney(false);
      }
    });

    collectNearbyShards();
    updateHud();
  }

  function drawBackground(time) {
    const sky = ctx.createLinearGradient(0, 0, 0, HEIGHT);
    sky.addColorStop(0, "#10283b");
    sky.addColorStop(0.48, "#1a3446");
    sky.addColorStop(1, "#081827");
    ctx.fillStyle = sky;
    ctx.fillRect(0, 0, WIDTH, HEIGHT);

    const moonGlow = ctx.createRadialGradient(730, 105, 8, 730, 105, 190);
    moonGlow.addColorStop(0, "rgba(215,232,215,.22)");
    moonGlow.addColorStop(0.25, "rgba(139,196,199,.09)");
    moonGlow.addColorStop(1, "rgba(139,196,199,0)");
    ctx.fillStyle = moonGlow;
    ctx.fillRect(520, 0, 410, 300);

    ctx.beginPath();
    ctx.arc(730, 105, 35, 0, Math.PI * 2);
    ctx.fillStyle = "#d9e3d2";
    ctx.globalAlpha = 0.78;
    ctx.fill();
    ctx.globalAlpha = 1;
    ctx.beginPath();
    ctx.arc(744, 96, 34, 0, Math.PI * 2);
    ctx.fillStyle = "#183347";
    ctx.fill();

    stars.forEach((star) => {
      const twinkle = state.reducedMotion ? 0.72 : 0.48 + Math.sin(time * 1.3 + star.phase) * 0.24;
      ctx.globalAlpha = twinkle;
      ctx.fillStyle = "#d6eee6";
      ctx.beginPath();
      ctx.arc(star.x, star.y, star.r, 0, Math.PI * 2);
      ctx.fill();
    });
    ctx.globalAlpha = 1;

    ctx.fillStyle = "#10283a";
    ctx.beginPath();
    ctx.moveTo(0, 240);
    ctx.lineTo(80, 170);
    ctx.lineTo(160, 225);
    ctx.lineTo(260, 150);
    ctx.lineTo(360, 226);
    ctx.lineTo(470, 166);
    ctx.lineTo(590, 236);
    ctx.lineTo(710, 162);
    ctx.lineTo(840, 220);
    ctx.lineTo(960, 160);
    ctx.lineTo(960, 360);
    ctx.lineTo(0, 360);
    ctx.closePath();
    ctx.fill();

    ctx.fillStyle = "rgba(112,174,175,.08)";
    for (let i = 0; i < 7; i++) {
      const y = 330 + i * 23;
      ctx.fillRect(0, y, WIDTH, 1);
    }
  }

  function drawIsland(x, y, scale, tint) {
    ctx.save();
    ctx.translate(x, y);
    ctx.scale(scale, scale);
    ctx.beginPath();
    ctx.moveTo(-155, 0);
    ctx.bezierCurveTo(-145, -42, -92, -60, -34, -51);
    ctx.bezierCurveTo(28, -73, 112, -43, 151, -7);
    ctx.bezierCurveTo(165, 12, 124, 38, 83, 51);
    ctx.bezierCurveTo(32, 79, -70, 70, -117, 43);
    ctx.bezierCurveTo(-151, 26, -167, 13, -155, 0);
    const top = ctx.createLinearGradient(0, -60, 0, 70);
    top.addColorStop(0, tint || "#8cae9e");
    top.addColorStop(0.32, "#557f79");
    top.addColorStop(1, "#142e3c");
    ctx.fillStyle = top;
    ctx.fill();
    ctx.strokeStyle = "rgba(202,224,194,.32)";
    ctx.lineWidth = 2;
    ctx.stroke();

    ctx.beginPath();
    ctx.moveTo(-125, 8);
    ctx.bezierCurveTo(-80, 25, -20, 18, 30, 24);
    ctx.bezierCurveTo(76, 24, 112, 5, 146, -4);
    ctx.strokeStyle = "rgba(219,225,177,.2)";
    ctx.lineWidth = 4;
    ctx.stroke();

    ctx.fillStyle = "rgba(8,26,37,.68)";
    ctx.beginPath();
    ctx.moveTo(-105, 45);
    ctx.lineTo(-70, 105);
    ctx.lineTo(-45, 62);
    ctx.lineTo(-15, 124);
    ctx.lineTo(18, 58);
    ctx.lineTo(55, 109);
    ctx.lineTo(85, 48);
    ctx.lineTo(115, 69);
    ctx.lineTo(90, 38);
    ctx.closePath();
    ctx.fill();

    ctx.strokeStyle = "rgba(141,225,207,.38)";
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.moveTo(-15, 17);
    ctx.lineTo(0, 35);
    ctx.lineTo(18, 17);
    ctx.stroke();
    ctx.restore();
  }

  function drawWorld(time) {
    drawBackground(time);

    const waterGlow = ctx.createLinearGradient(0, 300, 0, HEIGHT);
    waterGlow.addColorStop(0, "rgba(65,140,151,.13)");
    waterGlow.addColorStop(1, "rgba(4,17,29,.68)");
    ctx.fillStyle = waterGlow;
    ctx.fillRect(0, 300, WIDTH, 240);

    ctx.save();
    ctx.strokeStyle = "rgba(129,212,207,.18)";
    ctx.lineWidth = 2;
    ctx.shadowColor = "rgba(120,218,212,.45)";
    ctx.shadowBlur = 14;
    ctx.beginPath();
    ctx.moveTo(100, 270);
    ctx.bezierCurveTo(220, 238, 285, 298, 395, 270);
    ctx.bezierCurveTo(505, 242, 585, 298, 690, 270);
    ctx.bezierCurveTo(770, 250, 810, 272, 868, 270);
    ctx.stroke();
    ctx.restore();

    drawIsland(205, 270, 1.04, "#9bb7a2");
    drawIsland(505, 270, 0.96, "#8da99d");
    drawIsland(800, 270, 0.9, "#9bb8a5");

    ctx.save();
    ctx.strokeStyle = "rgba(189,205,174,.46)";
    ctx.lineWidth = 8;
    ctx.lineCap = "round";
    ctx.beginPath();
    ctx.moveTo(270, 272);
    ctx.lineTo(435, 272);
    ctx.moveTo(575, 272);
    ctx.lineTo(630, 272);
    ctx.moveTo(745, 272);
    ctx.lineTo(790, 272);
    ctx.stroke();
    ctx.strokeStyle = "rgba(80,125,125,.45)";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(270, 281);
    ctx.lineTo(435, 281);
    ctx.moveTo(575, 281);
    ctx.lineTo(630, 281);
    ctx.moveTo(745, 281);
    ctx.lineTo(790, 281);
    ctx.stroke();
    ctx.restore();

    ctx.save();
    ctx.globalAlpha = 0.48;
    ctx.fillStyle = "#d5d5b5";
    ctx.font = "10px Georgia";
    ctx.letterSpacing = "3px";
    ctx.fillText("THE QUIET ARCHIPELAGO", 355, 95);
    ctx.restore();

    shards.forEach((shard, index) => {
      if (shard.collected) return;
      const bob = state.reducedMotion ? 0 : Math.sin(time * 1.6 + shard.phase) * 7;
      const x = shard.x;
      const y = shard.y - 29 + bob;
      const glow = ctx.createRadialGradient(x, y, 1, x, y, 35);
      glow.addColorStop(0, "rgba(255,226,161,.45)");
      glow.addColorStop(1, "rgba(255,226,161,0)");
      ctx.fillStyle = glow;
      ctx.beginPath();
      ctx.arc(x, y, 35, 0, Math.PI * 2);
      ctx.fill();
      ctx.save();
      ctx.translate(x, y);
      ctx.rotate(time * 0.35 + index);
      ctx.fillStyle = "#f3d89e";
      ctx.strokeStyle = "rgba(255,249,214,.9)";
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.moveTo(0, -12);
      ctx.lineTo(8, 0);
      ctx.lineTo(0, 12);
      ctx.lineTo(-8, 0);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();
      ctx.restore();
    });

    drawBeacon(time);

    enemies.forEach((enemy) => drawWisp(enemy, time));
    drawPlayer(time);

    if (state.pulseFlash > 0) {
      const progress = 1 - state.pulseFlash / 0.48;
      ctx.beginPath();
      ctx.arc(player.x, player.y, 22 + progress * 175, 0, Math.PI * 2);
      ctx.strokeStyle = "rgba(151,239,226," + (0.55 * (1 - progress)) + ")";
      ctx.lineWidth = 3 * (1 - progress) + 0.5;
      ctx.shadowColor = "#8be7df";
      ctx.shadowBlur = 16;
      ctx.stroke();
      ctx.shadowBlur = 0;
    }

    if (state.mode === "won") drawWhale(time);

    if (state.messageTime > 0 && state.mode === "playing") {
      ctx.save();
      ctx.globalAlpha = Math.min(1, state.messageTime * 2);
      ctx.textAlign = "center";
      ctx.font = "italic 16px Georgia";
      ctx.fillStyle = "#d9e6dc";
      ctx.shadowColor = "rgba(0,0,0,.8)";
      ctx.shadowBlur = 12;
      ctx.fillText(state.message, WIDTH / 2, 460);
      ctx.restore();
    }
  }

  function drawBeacon(time) {
    const glowSize = beacon.active ? 86 : 48 + Math.sin(time * 1.8) * 5;
    const glow = ctx.createRadialGradient(beacon.x, beacon.y - 22, 3, beacon.x, beacon.y - 22, glowSize);
    glow.addColorStop(0, beacon.active ? "rgba(255,236,180,.58)" : "rgba(145,228,218,.25)");
    glow.addColorStop(1, "rgba(145,228,218,0)");
    ctx.fillStyle = glow;
    ctx.beginPath();
    ctx.arc(beacon.x, beacon.y - 22, glowSize, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = "#284858";
    ctx.beginPath();
    ctx.moveTo(beacon.x - 23, beacon.y + 12);
    ctx.lineTo(beacon.x - 17, beacon.y - 18);
    ctx.lineTo(beacon.x, beacon.y - 44);
    ctx.lineTo(beacon.x + 17, beacon.y - 18);
    ctx.lineTo(beacon.x + 23, beacon.y + 12);
    ctx.closePath();
    ctx.fill();
    ctx.strokeStyle = "rgba(205,228,205,.55)";
    ctx.lineWidth = 2;
    ctx.stroke();

    ctx.beginPath();
    ctx.arc(beacon.x, beacon.y - 24, 8 + (beacon.active ? 4 : Math.sin(time * 2) * 1.5), 0, Math.PI * 2);
    ctx.fillStyle = beacon.active ? "#ffe6a8" : "#8be7df";
    ctx.shadowColor = beacon.active ? "#ffe6a8" : "#8be7df";
    ctx.shadowBlur = 18;
    ctx.fill();
    ctx.shadowBlur = 0;
  }

  function drawWisp(enemy, time) {
    const glow = ctx.createRadialGradient(enemy.x, enemy.y, 1, enemy.x, enemy.y, 27);
    glow.addColorStop(0, enemy.stunned > 0 ? "rgba(255,222,162,.38)" : "rgba(145,224,218,.28)");
    glow.addColorStop(1, "rgba(145,224,218,0)");
    ctx.fillStyle = glow;
    ctx.beginPath();
    ctx.arc(enemy.x, enemy.y, 27, 0, Math.PI * 2);
    ctx.fill();
    ctx.save();
    ctx.translate(enemy.x, enemy.y);
    ctx.fillStyle = enemy.stunned > 0 ? "#f2d8a3" : "#9bded5";
    ctx.beginPath();
    ctx.moveTo(0, -10);
    ctx.bezierCurveTo(13, -8, 12, 8, 0, 13);
    ctx.bezierCurveTo(-12, 8, -13, -8, 0, -10);
    ctx.fill();
    ctx.fillStyle = "#173343";
    ctx.beginPath();
    ctx.arc(-3, -1, 1.5, 0, Math.PI * 2);
    ctx.arc(3, -1, 1.5, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }

  function drawPlayer(time) {
    const flicker = state.reducedMotion ? 1 : 0.9 + Math.sin(time * 8) * 0.08;
    ctx.save();
    ctx.translate(player.x, player.y);
    if (player.invulnerable > 0 && Math.floor(time * 12) % 2 === 0) ctx.globalAlpha = 0.42;

    const shadow = ctx.createRadialGradient(0, 10, 1, 0, 10, 22);
    shadow.addColorStop(0, "rgba(0,0,0,.42)");
    shadow.addColorStop(1, "rgba(0,0,0,0)");
    ctx.fillStyle = shadow;
    ctx.beginPath();
    ctx.ellipse(0, 12, 21, 9, 0, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = "#173346";
    ctx.beginPath();
    ctx.moveTo(0, -5);
    ctx.quadraticCurveTo(-20, 8, -11, 19);
    ctx.quadraticCurveTo(0, 24, 11, 19);
    ctx.quadraticCurveTo(19, 8, 0, -5);
    ctx.fill();
    ctx.strokeStyle = "rgba(171,214,204,.65)";
    ctx.lineWidth = 1.4;
    ctx.stroke();

    ctx.beginPath();
    ctx.arc(0, -8, 8, 0, Math.PI * 2);
    ctx.fillStyle = "#d9d6c2";
    ctx.fill();
    ctx.beginPath();
    ctx.arc(2, -10, 3.5, 0, Math.PI * 2);
    ctx.fillStyle = "#f5dca0";
    ctx.shadowColor = "#f5dca0";
    ctx.shadowBlur = 12 * flicker;
    ctx.fill();
    ctx.shadowBlur = 0;

    ctx.strokeStyle = "#b5d9cf";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(-4, 17);
    ctx.lineTo(-7, 22);
    ctx.moveTo(4, 17);
    ctx.lineTo(7, 22);
    ctx.stroke();
    ctx.restore();
  }

  function drawWhale(time) {
    const bob = state.reducedMotion ? 0 : Math.sin(time * 0.45) * 8;
    ctx.save();
    ctx.translate(560, 118 + bob);
    ctx.globalAlpha = 0.92;
    const glow = ctx.createRadialGradient(0, 0, 12, 0, 0, 220);
    glow.addColorStop(0, "rgba(145,224,218,.26)");
    glow.addColorStop(1, "rgba(145,224,218,0)");
    ctx.fillStyle = glow;
    ctx.beginPath();
    ctx.arc(0, 0, 220, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = "#8ec9c2";
    ctx.strokeStyle = "rgba(221,244,222,.7)";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(-175, 0);
    ctx.bezierCurveTo(-145, -64, -40, -78, 62, -44);
    ctx.bezierCurveTo(105, -29, 132, -18, 162, -35);
    ctx.bezierCurveTo(146, -5, 149, 13, 181, 25);
    ctx.bezierCurveTo(127, 22, 108, 51, 70, 54);
    ctx.bezierCurveTo(-24, 74, -135, 56, -175, 0);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = "rgba(29,75,88,.48)";
    ctx.beginPath();
    ctx.moveTo(-30, 40);
    ctx.quadraticCurveTo(4, 90, 53, 112);
    ctx.quadraticCurveTo(35, 55, 32, 43);
    ctx.fill();
    ctx.beginPath();
    ctx.moveTo(-88, 42);
    ctx.quadraticCurveTo(-111, 86, -144, 98);
    ctx.quadraticCurveTo(-123, 48, -105, 31);
    ctx.fill();

    ctx.fillStyle = "#173d50";
    ctx.beginPath();
    ctx.arc(118, -10, 4, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = "rgba(238,246,220,.6)";
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.moveTo(-118, -17);
    ctx.quadraticCurveTo(-72, -35, -26, -25);
    ctx.stroke();
    ctx.restore();
  }

  function frame(timestamp) {
    const delta = lastFrame ? (timestamp - lastFrame) / 1000 : 0;
    lastFrame = timestamp;
    state.elapsed += Math.min(delta, 0.05);
    update(delta);
    drawWorld(state.elapsed);
    requestAnimationFrame(frame);
  }

  function keyDown(event) {
    const key = event.key.toLowerCase();
    if (["arrowup", "arrowdown", "arrowleft", "arrowright", " "].includes(key)) event.preventDefault();
    if (["arrowup", "arrowdown", "arrowleft", "arrowright", "w", "a", "s", "d"].includes(key)) keys.add(key);
    if (event.repeat) return;
    if (key === "escape") {
      if (state.mode === "playing") pauseJourney();
      else if (state.mode === "paused") resumeJourney();
    } else if (key === "shift") dash();
    else if (key === "e") lightPulse();
    else if (key === "f") interact();
  }

  function keyUp(event) {
    keys.delete(event.key.toLowerCase());
  }

  ui.start.addEventListener("click", beginJourney);
  ui.resume.addEventListener("click", resumeJourney);
  ui.restart.addEventListener("click", beginJourney);
  ui.again.addEventListener("click", beginJourney);
  ui.pauseButton.addEventListener("click", pauseJourney);
  ui.sound.addEventListener("click", () => {
    soundEnabled = !soundEnabled;
    ui.sound.textContent = soundEnabled ? "♫" : "♪";
    ui.sound.setAttribute("aria-label", soundEnabled ? "Turn sound off" : "Turn sound on");
    if (soundEnabled) startAudio();
    else if (masterGain && audioContext) masterGain.gain.setTargetAtTime(0, audioContext.currentTime, 0.08);
    if (soundEnabled && masterGain && audioContext) masterGain.gain.setTargetAtTime(0.035, audioContext.currentTime, 0.12);
  });

  window.addEventListener("keydown", keyDown);
  window.addEventListener("keyup", keyUp);
  window.addEventListener("blur", () => { keys.clear(); touchKeys.clear(); });
  document.addEventListener("visibilitychange", () => {
    if (document.hidden && state.mode === "playing") pauseJourney();
  });

  document.querySelectorAll("[data-move]").forEach((button) => {
    const direction = button.dataset.move;
    const down = (event) => {
      event.preventDefault();
      touchKeys.add(direction);
      if (button.setPointerCapture && event.pointerId !== undefined) {
        try { button.setPointerCapture(event.pointerId); } catch (_) {}
      }
    };
    const up = (event) => {
      event.preventDefault();
      touchKeys.delete(direction);
    };
    button.addEventListener("pointerdown", down);
    button.addEventListener("pointerup", up);
    button.addEventListener("pointercancel", up);
    button.addEventListener("lostpointercapture", up);
    button.addEventListener("contextmenu", (event) => event.preventDefault());
  });
  $("mobileDash").addEventListener("pointerdown", (event) => { event.preventDefault(); dash(); });
  $("mobilePulse").addEventListener("pointerdown", (event) => { event.preventDefault(); lightPulse(); });
  ui.mobileInteract.addEventListener("pointerdown", (event) => { event.preventDefault(); interact(); });

  window.__LUMENFALL__ = Object.freeze({
    snapshot: () => ({
      mode: state.mode,
      time: state.time,
      player: { x: player.x, y: player.y, hearts: player.hearts },
      shardsCollected: collectedCount(),
      shards: shards.map((shard) => ({ x: shard.x, y: shard.y, collected: shard.collected })),
      beaconActive: beacon.active
    })
  });

  updateHud();
  requestAnimationFrame(frame);
})();
