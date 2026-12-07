"""Shared timing for the 3D scene (Blender) and the typography overlay (PIL).

Reads spec.json, build/timings.json (sentence times from voice.py) and
build/words.json (word times from align.py) and exposes:
  S[i]            sentence start/end
  cue(i, key)     time a spoken word starts ("word"), ends ("after:word"), or a
                  fraction of the sentence (float)
  SCENES          ordered scene windows {id: (t0, t1)}
"""
import json
import re
from pathlib import Path

FPS = 30


def norm(w):
    return re.sub(r"[^a-z0-9']", "", w.lower())


class Timeline:
    def __init__(self, ep):
        ep = Path(ep)
        self.ep = ep
        self.spec = json.loads((ep / "spec.json").read_text())
        b = ep / "build"
        self.tim = json.loads((b / "timings.json").read_text())
        self.S = self.tim["sentences"]
        self.words = json.loads((b / "words.json").read_text())["sentences"]
        self.duration = json.loads((b / "audio_qc.json").read_text())["duration"]
        self.nframes = int(-(-self.duration * FPS // 1))
        self.scene_by_id = {sc["id"]: sc for sc in self.spec["scenes"]}
        order = self.spec["scenes"]
        starts = []
        for sc in order:
            if sc.get("at_key"):
                starts.append(self.cue(sc["at"], sc["at_key"]) - 0.10)
            else:
                starts.append(max(0.0, self.S[sc["at"]]["start"] - 0.08))
        self.SCENES = {}
        for k, sc in enumerate(order):
            t1 = starts[k + 1] if k + 1 < len(order) else self.duration
            self.SCENES[sc["id"]] = (starts[k], t1)

    def fr(self, t):
        return int(round(t * FPS)) + 1

    def cue(self, i, key, nth=1):
        st = self.S[i]
        if isinstance(key, (int, float)):
            return st["start"] + float(key) * (st["end"] - st["start"])
        after = key.startswith("after:")
        k = norm(key.split(":", 1)[1] if after else key)
        ws = self.words[i]["words"]
        hits = [w for w in ws if norm(w["w"]) == k] or [w for w in ws if norm(w["w"]).startswith(k)]
        if len(hits) < nth:
            raise KeyError(f"cue word {key!r} (#{nth}) not found in sentence {i}: {[w['w'] for w in ws]}")
        w = hits[nth - 1]
        return st["start"] + (w["end"] if after else w["start"])

    def chunks(self, i):
        """Caption chunks of sentence i as (text, t0, t1), cued to the spoken words."""
        s = self.spec["sentences"][i]
        st = self.S[i]
        out = []
        ch = s["chunks"]
        times = [self.cue(i, key) for _, key in ch]
        for k, (text, _) in enumerate(ch):
            t0 = times[k] - (0.04 if k else 0.0)
            t1 = times[k + 1] - 0.04 if k + 1 < len(ch) else st["end"] + 0.10
            out.append((text, max(0.0, t0), t1))
        return out

    # ---- shared choreography: one place for every animation time, used by the 3D scene and the 2D overlay ----
    def plan(self):
        c, S = self.cue, self.SCENES
        P = {}
        # accounts: counter and gold bars build while the number is spoken (1 bar = 1,000 accounts)
        P["acc_t0"] = S["accounts"][0] + 0.15          # starts on "At Fidelity alone", lands as the number is spoken
        P["acc_t1"] = c(1, "workplace") - 0.05
        # stairs: 25 hops, the last one lands as "years" is spoken
        P["climb_t0"] = S["stairs"][0] + 0.30
        P["climb_t1"] = c(2, "years") + 0.20
        P["age_t"] = c(2, "58")
        P["years_t"] = c(2, "25")
        P["rate_t"] = c(2, "17")
        P["rate2_t"] = c(2, "of") + 0.15
        # survey
        P["sv_pop"] = S["survey"][0] + 0.05
        P["sv_79"] = c(3, "seventy")
        P["sv_reset"] = c(3, "and")
        P["sv_8in10"] = c(3, "eight")
        # careers
        P["car_t"] = [c(4, w) for w in ("engineer", "accountant", "teacher", "management", "attorney")]
        # caution
        P["ca_stamp"] = S["caution"][0] + 0.08
        P["ca_c1"] = c(5, "that")
        P["ca_c2"] = c(5, "self") + 0.25
        P["ca_bofa"] = c(5, "and")
        P["ca_groups"] = c(5, "bank")
        P["ca_1in4"] = c(5, "only")
        P["ca_hop"] = c(5, "one")
        # scale: 1,000 cubes land while "a thousand millions" is spoken
        P["mega_t0"] = S["scale"][0] + 0.12
        P["mega_t1"] = c(7, "millions") + 0.45
        P["ubs_num"] = c(8, "3302")
        # ubs columns
        P["ubs_l0"] = c(8, "about") + 0.08
        P["ubs_l1"] = c(8, "selfmade") - 0.05
        P["ubs_r0"] = c(8, "3")
        P["ubs_r1"] = c(8, "from") + 0.05
        P["ubs_note"] = c(8, "family") + 0.35
        # stakes
        t0 = S["stakes"][0]
        P["stk_seg"] = [t0 + 0.08, t0 + 0.40, c(9, "of") + 0.05, c(9, "of") + 0.50]
        P["stk_73"] = c(9, "seventy")
        P["stk_lab"] = c(9, "stakes")
        # paths / end
        P["pa_left"] = c(10, "millionaire")
        P["pa_left2"] = c(10, "steady")
        P["pa_ex"] = c(10, "for")
        P["pa_right"] = c(10, "billionaire")
        P["pa_right2"] = c(10, "owning")
        P["pa_banner"] = c(10, "neither")
        P["end_q"] = S["end"][0] + 0.08
        P["end_follow"] = c(12, "follow")
        return P


def ease_out(u):
    u = min(1.0, max(0.0, u))
    return 1.0 - (1.0 - u) ** 2


def ease_out_inv(v):
    v = min(1.0, max(0.0, v))
    return 1.0 - (1.0 - v) ** 0.5


def smooth(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


if __name__ == "__main__":
    import sys
    T = Timeline(sys.argv[1])
    print("duration", T.duration, "frames", T.nframes)
    for k, v in T.SCENES.items():
        print(f"{k:10s} {v[0]:6.2f} - {v[1]:6.2f}  ({v[1]-v[0]:.2f}s)")
    for i in range(len(T.S)):
        print(i, [(c[0], round(c[1], 2), round(c[2], 2)) for c in T.chunks(i)])
    for k, v in T.plan().items():
        print(k, [round(x, 2) for x in v] if isinstance(v, list) else round(v, 2))
