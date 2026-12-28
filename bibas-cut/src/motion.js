(() => {
  const timeline = gsap.timeline({paused: true});
  const duration = 78.2;
  const find = (selector, element = document) => Array.from(element.querySelectorAll(selector));
  const reveal = {
    lift: [{y: 18}, {y: 0}, .29, "power3.out"],
    slide: [{x: 34}, {x: 0}, .27, "power3.out"],
    wipe: [{clipPath: "inset(0 100% 0 0)"}, {clipPath: "inset(0 0 0 0)"}, .36, "power2.out"],
    pop: [{scale: .81}, {scale: 1}, .34, "back.out(1.42)"],
    stamp: [{scale: 1.47, rotation: -19}, {scale: 1, rotation: 0}, .28, "back.out(1.52)"],
    digits: [{y: 9, scale: .96}, {y: 0, scale: 1}, .30, "power3.out"],
    pulse: [{scaleX: .1}, {scaleX: 1}, .25, "power2.out"]
  };
  timeline.to(".ground-grid", {x: 34, y: 49, duration, ease: "none"}, 0);
  for (const chapter of find(".stage")) {
    const art = find(".art", chapter);
    const start = Number(chapter.dataset.start);
    if (!["pricing", "repositories", "close"].includes(chapter.dataset.chapter)) {
      timeline.fromTo(art, {opacity: start ? .58 : 1, scale: .986}, {
        opacity: 1, scale: 1, duration: .22, ease: "power2.out"
      }, start);
    }
    for (const cue of find(".cue", chapter)) {
      const time = Number(cue.dataset.at);
      const [from, to, span, ease] = reveal[cue.dataset.effect];
      timeline.fromTo(cue, {opacity: 0, ...from}, {opacity: 1, ...to, duration: span, ease}, time);
      if (cue.dataset.effect === "digits") {
        // Registry number-pop-in adapted to the display figures.
        timeline.fromTo(find(".number i", cue), {y: 20, scale: .84, opacity: 0}, {
          y: 0, scale: 1, opacity: 1, duration: .34, stagger: .031, ease: "back.out(1.55)"
        }, time + .04);
      }
    }
    for (const counter of find("[data-count]", chapter)) {
      const state = {value: Number(counter.dataset.from)};
      const first = Number(counter.closest(".cue").dataset.at);
      const suffix = counter.dataset.suffix || "";
      const update = () => {
        counter.textContent = Math.round(state.value).toLocaleString("en-US") + suffix;
      };
      timeline.fromTo(state, {value: state.value}, {
        value: Number(counter.dataset.count), duration: Number(counter.dataset.length),
        ease: "power2.out", onUpdate: update
      }, first);
    }
  }

  timeline.fromTo(".benches .page-line i", {x: -24, y: 16, opacity: .25}, {
    x: 0, y: 0, opacity: 1, duration: .29, stagger: .066, ease: "power3.out"
  }, .14);
  timeline.fromTo(".benches .page-line i", {y: 0}, {
    y: -11, duration: .24, stagger: .09, yoyo: true, repeat: 1, ease: "sine.inOut"
  }, 3.65);
  timeline.to(".lane-signal", {opacity: 0, duration: .18}, 4.28);
  timeline.fromTo(".bench-source", {opacity: 0, y: 18}, {
    opacity: 1, y: 0, duration: .25, ease: "power3.out"
  }, 6.28);
  timeline.fromTo(".bench-source i", {scaleX: .04, opacity: 0}, {
    scaleX: 1, opacity: 1, duration: .39, ease: "power2.out"
  }, 7.14);
  timeline.to(".bench-source", {y: -9, opacity: 0, duration: .20, ease: "power2.in"}, 8.84);
  timeline.fromTo(".challenger", {borderColor: "#b174d4"}, {
    borderColor: "#ff9bd7", boxShadow: "0 0 38px #e11d8f68", duration: .38, ease: "power2.out"
  }, 8.39);
  timeline.to(".benches", {opacity: .7, duration: .42}, 10.45);
  timeline.fromTo(".large-flow .wire", {scaleX: .05}, {
    scaleX: 1, duration: .34, stagger: .39, ease: "power3.out"
  }, 12.7);
  timeline.fromTo(".large-flow .wire i", {x: 0}, {x: 93, duration: .44, stagger: .4}, 13.42);

  timeline.fromTo(".tile-grid i", {opacity: .32, scale: .96}, {
    opacity: .68, scale: 1, duration: .21, stagger: .067, ease: "sine.inOut"
  }, 19.58);
  timeline.to(".tile-grid i", {
    backgroundColor: "#8a326e", borderColor: "#f16ac0", opacity: 1, duration: .22, stagger: .067
  }, 20.74);
  timeline.set(".contact-detail", {opacity: 0}, 15.39);
  timeline.to("#stage-run .dash, .run-payoff", {opacity: .12, duration: .21}, 24.15);
  timeline.fromTo(".contact-detail", {opacity: 0, x: -14}, {
    opacity: 1, x: 0, duration: .22, ease: "power2.out"
  }, 24.34);
  timeline.fromTo(".rank-list .record strong", {opacity: 0, x: -12}, {
    opacity: 1, x: 0, duration: .27, stagger: .25, ease: "power3.out"
  }, 27.03);
  timeline.to(".rank-list .record:first-child", {borderColor: "#f86bbb", duration: .29}, 28.93);

  timeline.fromTo(".price-table", {opacity: .32, scale: .98}, {
    opacity: .68, scale: 1, duration: .32, ease: "power2.out"
  }, 30.69);
  timeline.fromTo(".row-focus", {opacity: 0, scaleX: .06}, {
    opacity: 1, scaleX: 1, duration: .37, ease: "power3.out"
  }, 33.62);
  timeline.to(".price-table", {opacity: .34, scale: 1.035, duration: .38, ease: "power2.out"}, 35.13);
  timeline.to(".extract-top .wire", {backgroundColor: "#d1f88b", duration: .33}, 38.25);
  timeline.fromTo(".extract-top .wire i", {x: 0, opacity: .2}, {
    x: 268, opacity: 1, duration: .79, ease: "power2.out"
  }, 38.37);
  timeline.to(".repo-surface", {opacity: .35, duration: .27, ease: "power2.out"}, 47.44);
  timeline.to(".repo-key", {scale: .88, y: -12, duration: .3, ease: "power2.out"}, 48.39);

  timeline.to(".settings .cue:first-child", {opacity: .5, duration: .25}, 52.39);
  timeline.to(".rerun-rows .cue:nth-child(2) .record", {opacity: .53, duration: .25}, 55.08);
  timeline.to(".rerun-rows .cue:last-child .record", {borderColor: "#f775bd", duration: .25}, 56.67);
  timeline.to(".spreadsheet .cue:nth-child(2) .table-row", {
    backgroundColor: "#edc1e4", duration: .3, ease: "power2.out"
  }, 60.92);
  timeline.to(".spreadsheet .cue:nth-child(2) .table-row span:nth-child(2)", {
    color: "#8b165d", duration: .22, ease: "power2.out"
  }, 62.40);
  timeline.fromTo(".sign-flow .wire", {scaleX: .03}, {scaleX: 1, duration: .43, ease: "power2.out"}, 70.84);
  timeline.fromTo(".send", {scale: .84, opacity: .47}, {
    scale: 1, opacity: 1, duration: .31, ease: "back.out(1.45)"
  }, 75.64);
  timeline.to(".comment", {y: -8, duration: .29, ease: "power2.out"}, 75.92);

  for (const token of find(".caption-word")) {
    const group = token.closest(".caption");
    const end = Number(group.dataset.start) + Number(group.dataset.duration);
    timeline.set(token, {"--active": 1}, Number(token.dataset.on));
    timeline.set(token, {"--active": 0}, Math.min(end, Number(token.dataset.off)));
  }

  window.__timelines = window.__timelines || {};
  window.__timelines.main = timeline;
})();
