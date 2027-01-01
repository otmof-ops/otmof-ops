<a name="top"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117%2C35:431407%2C70:c2410c%2C100:f97316&height=250&section=header&text=OTMOF-OPS&fontSize=84&fontColor=ffffff&fontAlignY=38&animation=fadeIn&desc=nothing%20real%20happens%20unless%20you%20burn&descSize=21&descAlignY=60&descAlign=50">
  <source media="(prefers-color-scheme: light)" srcset="https://capsule-render.vercel.app/api?type=waving&color=0:fff7ed%2C40:fdba74%2C75:f97316%2C100:c2410c&height=250&section=header&text=OTMOF-OPS&fontSize=84&fontColor=431407&fontAlignY=38&animation=fadeIn&desc=nothing%20real%20happens%20unless%20you%20burn&descSize=21&descAlignY=60&descAlign=50">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117%2C35:431407%2C70:c2410c%2C100:f97316&height=250&section=header&text=OTMOF-OPS&fontSize=84&fontColor=ffffff&fontAlignY=38&animation=fadeIn&desc=nothing%20real%20happens%20unless%20you%20burn&descSize=21&descAlignY=60&descAlign=50" alt="OTMOF-OPS: nothing real happens unless you burn" width="100%">
</picture>

<p align="center">
  <a href="https://github.com/otmof-ops/cig-script">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=2800&pause=900&color=F97316&center=true&vCenter=true&width=820&height=48&lines=%3E+cig+run+whoami.cig;Automation+scripts+that+can%27t+hurt+you+by+accident.;Every+burn+written+down+before+it+happens.;A+dry+run+you+can+trust.+Rollback+you+never+wrote.;Four+kinds+of+no%2C+each+one+says+where+to+look.;A+language%2C+a+VM%2C+a+compiler+with+its+own+back+end.;%3E+exit+0" alt="cig run whoami.cig: automation scripts that can't hurt you by accident"/>
  </a>
</p>

<p align="center">
  <img src="https://hits.sh/github.com/otmof-ops.svg?style=for-the-badge&label=PROFILE%20VIEWS&color=f97316&labelColor=0d1117" alt="profile views"/>
  <a href="https://github.com/otmof-ops?tab=followers"><img src="https://img.shields.io/github/followers/otmof-ops?label=FOLLOWERS&style=for-the-badge&color=c2410c&labelColor=0d1117" alt="followers"/></a>
  <img src="https://img.shields.io/badge/STATUS-LIT-f97316?style=for-the-badge&labelColor=0d1117" alt="status: lit"/>
  <img src="https://img.shields.io/badge/NICOTINE-0_MG-2ea44f?style=for-the-badge&labelColor=0d1117" alt="nicotine: 0 mg"/>
</p>

<p align="center">
  <a href="#about"><kbd> 👤 about </kbd></a>&nbsp;
  <a href="#family"><kbd> 🔥 the cig family </kbd></a>&nbsp;
  <a href="#feel"><kbd> 🤝 nicer to use </kbd></a>&nbsp;
  <a href="#lab"><kbd> 🧪 the lab </kbd></a>&nbsp;
  <a href="#numbers"><kbd> ⏱️ numbers </kbd></a>&nbsp;
  <a href="#tools"><kbd> 🧰 tools </kbd></a>&nbsp;
  <a href="#releases"><kbd> 🚀 releases </kbd></a>&nbsp;
  <a href="#stats"><kbd> 📈 stats </kbd></a>&nbsp;
  <a href="#rules"><kbd> 📜 rules </kbd></a>
</p>

---

<a name="about"></a>
## :bust_in_silhouette: `$ cig run about.cig`

```yaml
handle:      otmof-ops
building:    the cig family, two languages, a compiler and the tools around them
flagship:    CigScript, automation scripts that can't hurt you by accident
the_rule:    nothing real happens unless you burn
stack:       Rust · Python · Bash
believes_in: dry runs you can trust, a journal for every burn, numbers you can check
right_now:   taking the fastest languages apart, one measured experiment at a time, until cig is level or ahead
```

**Working on:** [level with or ahead of the best language in every tier](https://github.com/otmof-ops/cig-script/issues/388) · [cig Flint, a back end of cig's own](https://github.com/otmof-ops/cig-compile/issues/144) · next: [libraries, native first](https://github.com/otmof-ops/cig-script/issues/282) · and then [cig, written in cig](https://github.com/otmof-ops/cigar-script/issues/50)

> [!NOTE]
> A **burn** is CigScript's word for a side effect. Reads are free; anything that changes the world sits inside a `burn { }` block, where it's journaled *before* it happens, so a run you regret can be reversed with `cig unburn`. What can't be undone, like a process you ran, is marked *irreversible* in the plan, so you see it coming.

---

<a name="family"></a>
## :fire: `$ ciginstaller install carton`

<table>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/otmof-ops/cig-script"><img src="https://raw.githubusercontent.com/otmof-ops/cig-script/main/docs/assets/logo.svg" alt="CigScript" height="72"></a>

**Automation scripts that can't hurt you by accident.** A small scripting language for the jobs you'd otherwise hand to a Python file or a bash script, with one rule the others don't have: nothing changes the world outside a `burn { }` block.

- `--dry-run` runs the script for real and only *plans* the burns
- every burn journaled before it happens; `cig unburn <id>` reverses a run you regret, except the processes it ran, which the plan marks irreversible
- four kinds of **no**, each one telling you where to look

<a href="https://github.com/otmof-ops/cig-script/releases"><img src="https://img.shields.io/github/v/release/otmof-ops/cig-script?style=flat-square&label=release&color=f97316&labelColor=0d1117&display_name=tag" alt="latest release"></a> <img src="https://img.shields.io/badge/Rust-0d1117?style=flat-square&logo=rust&logoColor=f97316" alt="Rust">

</td>
<td width="50%" valign="top">

<a href="https://github.com/otmof-ops/cig-compile"><img src="https://raw.githubusercontent.com/otmof-ops/cig-compile/main/docs/assets/logo.svg" alt="CigCompile" height="72"></a>

**Your CigScript scripts, as programs that run with nothing installed.** One file for any machine cig is released for, doing exactly what `cig run` does: the same burns, plan, journal and undo.

- machine code for the loops and functions where it pays, by default, and cig's VM for the rest
- `cigcompile verify`, SSH signatures, a pass and a CycloneDX SBOM
- the same script, compiler and runtime make the same file on any machine

<a href="https://github.com/otmof-ops/cig-compile/releases"><img src="https://img.shields.io/github/v/release/otmof-ops/cig-compile?style=flat-square&label=release&color=f97316&labelColor=0d1117&display_name=tag" alt="latest release"></a> <img src="https://img.shields.io/badge/Rust-0d1117?style=flat-square&logo=rust&logoColor=f97316" alt="Rust">

</td>
</tr>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/otmof-ops/cig-orchestrator"><img src="https://raw.githubusercontent.com/otmof-ops/cig-orchestrator/main/docs/assets/logo.svg" alt="cig-orchestrator" height="72"></a>

**Every language in the project, one chain, no glue script.** Runs the toolchains and scripts a project already has, with a dry run, rollback, and values passed between languages.

- knows the standard workflow of 61 toolchains
- glue scripts: 0

<a href="https://github.com/otmof-ops/cig-orchestrator/releases"><img src="https://img.shields.io/github/v/release/otmof-ops/cig-orchestrator?style=flat-square&label=release&color=f97316&labelColor=0d1117&display_name=tag" alt="latest release"></a>

</td>
<td width="50%" valign="top">

<a href="https://github.com/otmof-ops/cigar-script"><img src="https://raw.githubusercontent.com/otmof-ops/cigar-script/main/docs/assets/logo.svg" alt="CigarScript" height="72"></a>

**CigScript, grown deeper: three strengths, chosen per file.** The same words and the same rule, with types, ownership and more when you ask for them.

- **mild** is CigScript as it is; **medium** adds types, records, enums, `match`, modules and interfaces
- **full** adds ownership, channels, sized numbers and more, and is mostly built

<a href="https://github.com/otmof-ops/cigar-script/releases"><img src="https://img.shields.io/github/v/release/otmof-ops/cigar-script?style=flat-square&label=release&color=f97316&labelColor=0d1117&display_name=tag" alt="latest release"></a> <img src="https://img.shields.io/badge/Rust-0d1117?style=flat-square&logo=rust&logoColor=f97316" alt="Rust">

</td>
</tr>
<tr>
<td colspan="2" valign="top">

<a href="https://github.com/otmof-ops/cig-installer"><img src="https://raw.githubusercontent.com/otmof-ops/cig-installer/main/docs/assets/logo.svg" alt="cig-installer" height="72"></a>

**Install, pin, update and remove the CigScript family, one carton at a time.** Every build is checked before it runs, and every change is a journaled transaction that ends in one atomic switch; `ciginstaller rollback` puts the previous carton back. Telemetry: 0.

<a href="https://github.com/otmof-ops/cig-installer/releases"><img src="https://img.shields.io/github/v/release/otmof-ops/cig-installer?style=flat-square&label=release&color=f97316&labelColor=0d1117&display_name=tag" alt="latest release"></a> <img src="https://img.shields.io/badge/Rust-0d1117?style=flat-square&logo=rust&logoColor=f97316" alt="Rust">

</td>
</tr>
</table>

<details>
<summary><b>🔥 CigScript: the burn model</b></summary>
<br>

<p align="center"><img src="https://raw.githubusercontent.com/otmof-ops/cig-script/main/docs/assets/burn-model.svg" alt="The burn model: check, run, burn, kernel, journal, rollback" width="820"></p>

| | |
|---|---|
| **What you write** | an ordinary script: read files, transform data, run commands |
| **What changes the world** | only what sits inside a `burn { }` block |
| **What `--dry-run` shows** | exactly what the real run will do on the same inputs, planned through a ghost filesystem, so a step that reads what an earlier one wrote still works |
| **What happens first** | every burn is written to a journal, with a copy of what it's about to change |
| **What you can take back** | a run you regret, newest change first, with `cig unburn <id>`; processes you ran are marked irreversible in the plan, so you see them coming |

> 💡 Try any script with `cig run --dry-run` first: it plans every burn and changes nothing.

</details>

<details>
<summary><b>⚙️ cig-compile: build it, plan it, burn it, verify it, unburn it</b></summary>
<br>

<p align="center"><img src="https://raw.githubusercontent.com/otmof-ops/cig-compile/main/docs/assets/terminal.svg" alt="cigcompile build tidy-downloads.cig makes one program; the program shows its plan with --dry-run, moves five files for real, cigcompile verify finds every part as a build writes it, and --unburn-last 1 puts every file back" width="820"></p>

</details>

<details>
<summary><b>🔗 cig-orchestrator: the glue script, and the chain that replaces it</b></summary>
<br>

<p align="center"><img src="https://raw.githubusercontent.com/otmof-ops/cig-orchestrator/main/docs/assets/glue-vs-chain.svg" alt="Before: a glue script calls Python, Node and bash by hand and scrapes their output. After: one chain passes values between them as data and can be undone." width="820"></p>

</details>

<details>
<summary><b>🚬 CigarScript: three strengths</b></summary>
<br>

<p align="center"><img src="https://raw.githubusercontent.com/otmof-ops/cigar-script/main/docs/assets/strengths.svg" alt="Three strengths, each including the one below: mild is CigScript as it is, medium adds types, records, enums, match, modules and interfaces, and full adds ownership, parallel loops, channels, sized numbers and layered meanings. The burn rule holds at every strength. Mild and medium are built; full is built except calls into Rust and C, unchecked blocks and some within contexts." width="820"></p>

</details>

---

<a name="feel"></a>
## :handshake: `$ cig run ship.cig`

**Nicer to use, and nothing given up for it.** Three steps, and the last one fails. This is a real session, and nobody wrote a line of clean-up code for it:

```cig
burn {
  fs.mkdir("site")
  fs.write_text("site/index.html", "<h1>hello</h1>")
  proc.run("kubectl", ["apply", "-f", "site.yml"])
}
```

```text
$ cig run ship.cig
Don't see any cigarettes.
error[E551 runtime]: proc.run: could not start `kubectl`: no such file or directory
  --> ship.cig:4:3
  |
4 |   proc.run("kubectl", ["apply", "-f", "site.yml"])
  |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  = hint: check with proc.which(name); install it, or give the full path
  = explain: cig explain E551
  = doctor: I think the program is not on PATH for this run (can't see any ciggies bro), because I checked each
    directory on PATH, looking for the program named in the message and found no `kubectl` in the 2 directories on PATH.
  = fix: proc.which(name) to check; give the full path, or fix PATH in the environment the run inherits
unburn: rolling back this run's burns
  cannot undo run kubectl apply -f site.yml
  restored write site/index.html (removed site/index.html)
  restored mkdir site (removed site)
```

It names the place, says what it checked, puts back what it can and owns up to what it can't.

| What you do | What you get for it | What you never had to do |
|---|---|---|
| type `cig run` | a bytecode VM, and machine code that comes while the script runs † | add a build step, a flag or a type |
| put changes in `burn { }` | a journal written before each one, and a run that fails puts itself back | write rollback |
| add `--dry-run` | the plan of the real run, on the same inputs, with nothing changed | write a second script that pretends |
| regret it on Friday | `cig unburn <id>` | restore a backup |
| get it wrong | which of four kinds of no it is, where, and what was checked to say so | search for the message |
| add types, in CigarScript | checks, minus every one that's proven: twelve typed programs execute 0.92 of the instructions of the same programs without types, where they took 3.2 times as many † | pay for them |
| wonder why it's fast, or isn't | `cig run --explain-tiers` says what ran where, and why | read a profiler's output |

† On `main`, in the next release. A script of up to 4 KiB is on the VM from its first run there. In 1.26.0 that's its third, and `cig cherry warm` makes the machine code. What `cigcompile build` makes has it already, on Linux.

### :pencil2: Write it the obvious way

**When a line that everybody writes is slow, that's cig's bug and not yours.** Most languages have a page of advice for this: join a list and don't add to a text, don't copy in a loop, compile the pattern first. We went through what scripts do all day and asked of each thing how long it takes for four times as much. What took sixteen times as long got mended in the runtime, so there's no advice to follow:

| What you'd write anyway | How often | It took | It takes † |
|---|---:|---:|---:|
| `out += "ab"` | 200,000 times | 855 ms | 9 ms |
| `out = "${out}${price},"`, and the price is a decimal number | 80,000 times | 7.1 s | 0.02 s |
| `xs = xs + [x]` | 80,000 times | 3.5 s | 0.004 s |
| `xs.unique()` | 16,000 records | 1.7 s | 0.002 s |
| `text[i]`, all the way through a text with an `é` in it | 40,000 characters | 46 ms | 1.3 ms |
| `xs.remove(0)`, until the queue is empty | 80,000 items | 1.1 s | 0.003 s |
| `xs.insert(0, x)` | 80,000 items | 1.1 s | 0.005 s |
| `text.matches(word, pattern)` in a loop, with the pattern written right there | each time | 2 µs | 0.04 µs |
| `exhale line`, into a pipe | 200,000 lines | 136 ms | 41 ms |

And a script can't tell, except by the clock. A text or a list that somebody else still holds is copied as before, and lines that are gathered are written before anything else that the script does where somebody could see it. ([records](https://github.com/otmof-ops/cig-script/tree/main/docs/decisions) 0033, 0040, 0042, 0043 and 0045)

**Objects and small functions, too.** `p = {}` and then `p.name = …`, `p.age = …`, line by line: that's how people build a record, and each of those lines used to be a request to the runtime. An object that gets eight fields so takes a tenth of the cycles it took. And nobody should write a loop by hand because `map` is slow: ten items go through `x + 1` in 100 cycles, where they took 737, since the loop is made right where you call `map`, with your function in it. A function you write on the spot, as in `rows.filter(pack(r) => r.id == wanted.id)`, is handed what it uses from around it, and no frame is put up for it any more: an object with two functions, made, used and let go of, takes 0.61 of the cycles. What a function had in its hands is given back soon after it's done. Two lists of a million texts, one after the other, take 69 MB at the peak and not 99. † ([records](https://github.com/otmof-ops/cig-compile/tree/main/docs/decisions) 0039 and 0044, [record](https://github.com/otmof-ops/cig-script/blob/main/docs/decisions/0037-nothing-is-left-above-machine-code.md) 0037)

**Nothing to pull out of a loop by hand.** Most style guides tell you to put `self.bodies` into a variable before the loop. You don't have to. What every turn reads and no turn changes is read once, in front of the loop, with everything there is to ask about it. NBody of Are We Fast Yet, which is written the plain way, now takes 0.86 of its cycles. † ([record](https://github.com/otmof-ops/cig-compile/blob/main/docs/decisions/0053-what-stays-the-same-in-a-loop-is-read-once.md) 0053)

**Move things around as you like.** A list, a map and a text say how many places hold them, and one that went from a place to another used to be counted up for the one and down for the other. Where both are in sight nobody counts any more: two items change places, a record goes to the front of a chain, a function hands its result on. Towers of Are We Fast Yet, which does little but move disks, takes 0.62 of its cycles. And `c == " " or c == "\t" or c == "\n"` looks at the character once, however many you hold it against. Json of the same suite takes 0.95 of its cycles for that. † (records [0054](https://github.com/otmof-ops/cig-compile/blob/main/docs/decisions/0054-a-value-that-moves-takes-its-holder-along.md) and [0055](https://github.com/otmof-ops/cig-compile/blob/main/docs/decisions/0055-who-knows-the-answer-goes-past-the-question.md))

**Cut it into small functions.** A call used to save and fetch what every function needs: where its variables are, how many steps are left, the record of who called. Now those have the same registers of the processor in all of cig's machine code, on x86-64 and on ARM, so a call hands them on by leaving them where they are, and a return writes nothing that can be found out without it. Of Are We Fast Yet, List takes 0.87 of its cycles for that, Permute 0.88 and Towers 0.84. A program that runs wild still stops at the same step, on the same line, with the same trace. † ([record 0056](https://github.com/otmof-ops/cig-compile/blob/main/docs/decisions/0056-four-registers-are-every-bodys.md))

**An object is gone the moment you're done with it.** Give an object functions of its own, `self.get = pack() => self.n`, and the two hold each other: the object has the function, and the function has the object. cig used to search for such rings now and then, and with an object of two functions that was half of all the work. Now it sees at once when nobody else has the object, and lets it go there and then, functions and all. Making one with two functions, calling both and letting it go takes 0.60 of the time compiled and 0.72 on the VM. And options over defaults, `defaults.merge(options)`, stay a record: a function that reads them in a loop takes 0.29 of its cycles in machine code. † (records [0027](https://github.com/otmof-ops/cig-script/blob/main/docs/decisions/0027-a-function-kept-by-itself-goes-with-its-call.md) and [0031](https://github.com/otmof-ops/cig-script/blob/main/docs/decisions/0031-a-map-read-from-data-is-a-record.md))

**Being careful costs nothing.** A `try` in every turn of a loop, a `finally` that puts things back: that's how a script should look, and you shouldn't have to think about what it costs. In cig's machine code four hundred million turns over a list take 12.8 billion instructions with a `try` in each and without one, where the `try` alone made it 112 billion. An error finds its way by where it was raised, so nobody pays for one that never comes. And a `finally` is written out on every way that leaves it, each `break` and each early `snuff` too. Bad rows don't slow the good ones either: a function that's handed null where it wants a list raises its error and keeps its machine code. † (records [0038](https://github.com/otmof-ops/cig-script/blob/main/docs/decisions/0038-a-try-is-found-when-something-is-raised.md) and, for the compiler, [0030](https://github.com/otmof-ops/cig-compile/blob/main/docs/decisions/0030-a-body-is-made-from-a-picture-of-its-frame.md))

**The first start counts, on the machine you have.** `cig run` makes machine code while your script runs, and nobody has to ask for it. We used to measure that on a quiet machine. Then we started three scripts 90 times on a laptop with a browser open: 19 of those starts ran 1.7 to 12 times slower than the others, because the browser kept the compiler waiting. Now it gets its turn for as long as your script waits for it, and none of 90 does. A large program of your own starts with what it needs, too. `cig-orchestrator help`, compiled, runs four functions of 599, and used to read and check the machine code of all of them first. Now it takes 0.58 of its cycles, and 22 MB of memory where it took 46 ([record 0051](https://github.com/otmof-ops/cig-script/blob/main/docs/decisions/0051-a-programs-machine-code-comes-as-it-is-wanted.md)). † ([record 0015](https://github.com/otmof-ops/cig-script/blob/main/docs/decisions/0015-native-code-comes-while-the-script-runs.md))

### :lock: The promises, and who holds cig to them

Speed is worth nothing if a script can tell. So none of this moved while cig got faster:

- **Machine code changes nothing a script can see.** Every night random programs run as bytecode and as machine code, and the machine code arrives at any of a script's first 300 steps. When that went in, 50,756 such runs were held against the plain interpreter. None differed.
- **A wrong guess costs time, never a result.** Machine code tests what it guessed and goes back to the VM where it guessed wrong ([record](https://github.com/otmof-ops/cig-script/blob/main/docs/decisions/0008-exits-for-guesses.md)). A function that's slower as machine code gets its bytecode back ([record](https://github.com/otmof-ops/cig-script/blob/main/docs/decisions/0017-a-run-that-lasts-tries-its-native-code.md)).
- **An undoing gets to its end.** Ctrl-C, a kill or a power cut in the middle of `cig unburn`: say it once more, and it goes on from there. We didn't take our own word for that. In a test that doesn't believe any argument, what a power cut can leave at any point of a run is tried, state by state: we cut the power 31,579 times, and every one of the 22,782 different disks came back as promised. The test had to earn its keep first. It found a move to a full disk that destroyed the original, in every release up to 1.26.0, and that's mended with the rest. † ([record](https://github.com/otmof-ops/cig-script/blob/main/docs/decisions/0049-what-a-run-waits-for-and-an-undoing-that-is-cut-short.md))
- **Too large is an error, and not the end.** `t = t + t` in a loop, or forty turns of `l = [l, l]` and then printing `l`, asks for more memory than any machine has. Whoever makes a text or a list asks first now. So the line that wanted it gets `E514`, your `ashtray` can take it, and the journal is closed as it should be. In 1.26.0 that was the end of cig itself, with no report. Every builtin stands in a table of the tests, and one that's missing from it is a red test. † ([record](https://github.com/otmof-ops/cig-script/blob/main/docs/decisions/0052-who-makes-a-value-asks-for-its-memory-first.md))
- **Nothing is lost quietly.** An integer that overflows is an error, in machine code too. A native run that leaves one list more behind than its bytecode does fails the suite.
- **What's kept can't be swapped.** Each function's machine code is signed, and checked before it runs. No page of memory is writable and executable at once, on any system ([record](https://github.com/otmof-ops/cig-script/blob/main/docs/decisions/0024-native-code-on-windows-and-macos.md)).
- **The same inputs give the same plan.** Maps keep their order, folders are listed sorted, and nothing is random. That's what makes a dry run worth reading.

---

<a name="lab"></a>
## :test_tube: `$ cig bench --against main`

**Every idea has to win its place.** It's built, then measured against the build before it, program by program. What wins is kept, what loses is thrown out, and both are written down in [public](https://github.com/otmof-ops/cig-script/tree/main/docs/decisions) [records](https://github.com/otmof-ops/cig-compile/tree/main/docs/decisions). Some that won since the last release:

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/gains.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/gains-light.svg">
    <img src="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/gains.svg" alt="Cycles after a change over those before it: machine code calls machine code 0.45, machine code from a picture of the whole frame 0.71, methods called straight from an object 0.86 and lists and maps made by machine code 0.82, over twelve programs of Are We Fast Yet; larger functions written where they're called 0.64 on Bounce; a try that costs nothing until something is raised 0.63 for a script that turns texts into numbers; texts compared in the machine code 0.52 on a program that parses JSON; a place learns the shape it makes 0.31 for an object of eight fields; JSON read in one pass of cig's own 0.55 over six kinds of texts; texts compared eight bytes at a time 0.40 for names of 47 characters; JSON written straight from the values 0.31 for a list of records; a list sorted by numbers that stand for its keys 0.24 for ten thousand numbers or names; a function handed to map, called in one go 0.44 for ten items through x + 1; a finally written out on every way 0.18 for a loop with one in each turn; the fields of an object in its own block 0.85 on seven programs of Are We Fast Yet; a number that may be of two kinds, taken for a float, 0.62 for two tables multiplied; a text made longer where it lies 0.70 for a script that reads a table by its characters; a list's last item handed over 0.82 for a script that finds its ways through a graph; an object gets its fields one after the other 0.17 for one of three fields; map and filter are loops where they're called 0.81 for a script that fills a template; a key is found with one look 0.81 for counts.inc(word); a build holds what the runs met, and no more, 0.93 for the first runs of 27 programs; a question that only chooses, made without a jump 0.87 for a script that finds its ways through a graph; what stays the same in a loop, read once 0.86 for NBody; a function made on the way, with no frame for it 0.61 for an object with two functions; a large program reads the machine code that it calls 0.58 for cig-orchestrator help, compiled; a value that moves takes its holder along 0.62 for Towers; who knows the answer goes past the question 0.95 for Json" width="820">
  </picture>
</p>

And beside the clock:

- **cig Flint, a compiler back end of cig's own.** One pass, written for this language alone. Over 43 programs its code takes 6.6% fewer cycles than Cranelift's in 0.57 of the bytes, and compiling takes 0.58 of the cycles. It makes the machine code on x86-64 and on ARM. ([record](https://github.com/otmof-ops/cig-compile/blob/main/docs/decisions/0016-our-own-on-x86-64.md))
- **Machine code on the very first run, on one processor too.** A script asks for it after some three milliseconds and goes on meanwhile. On a machine with a single processor, first runs of a quarter to half a second take 0.16 to 0.27 of the time they took. ([record](https://github.com/otmof-ops/cig-script/blob/main/docs/decisions/0015-native-code-comes-while-the-script-runs.md))
- **A smaller start.** A one-line script holds 2.4 MB at its peak where it held 5.1. ([record](https://github.com/otmof-ops/cig-script/blob/main/docs/decisions/0014-a-release-is-built-from-a-profile.md))
- **Compiling on every core.** The largest script we have, 612 kB, builds in 1.0 seconds on six processors, where it took 2.8. The bytes are the same however many there are. ([record](https://github.com/otmof-ops/cig-compile/blob/main/docs/decisions/0034-functions-are-made-side-by-side.md))

<details>
<summary><b>🗑️ What was thrown out again, and why</b></summary>
<br>

| The idea | What happened to it |
|---|---|
| Values of 8 bytes where cig has 16, as LuaJIT and JavaScriptCore pack them | built twice from one source and measured: all 15 programs slower, 1.13 times the cycles in the mean ([record](https://github.com/otmof-ops/cig-compile/blob/main/docs/decisions/0015-a-value-stays-sixteen-bytes.md)) |
| Machine code for every function that can have it | 0.71 of the cycles over twelve programs, and one of them lost 25%. Functions that ask the runtime at every step are better off as bytecode, so a plan for the whole program picks now ([record](https://github.com/otmof-ops/cig-compile/blob/main/docs/decisions/0026-one-plan-for-a-module.md)) |
| Teaching the old code generator to remember more | slower, by 7 to 25%. The one that replaced it, built around a picture of the whole frame, takes 0.71 ([record](https://github.com/otmof-ops/cig-compile/blob/main/docs/decisions/0030-a-body-is-made-from-a-picture-of-its-frame.md)) |

</details>

<p align="center">
  <a href="https://github.com/otmof-ops/cig-script/blob/main/CHANGELOG.md"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/landed.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/landed-light.svg">
    <img src="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/landed.svg" alt="Fresh on main: the newest entries of cig-script's and cig-compile's changelogs, read again every day" width="820">
  </picture></a>
</p>

---

<a name="numbers"></a>
## :stopwatch: `$ python3 bench/compare/compare.py --rounds 21`

CigScript's 25 benchmark programs, written again in Python (all 25), JavaScript (24), Lua (21) and Rust (8), timed side by side on one machine with every run's output checked. Every number is made from the raw samples by one script and made again by a second, written apart from it.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/headline.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/headline-light.svg">
    <img src="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/headline.svg" alt="Compiled at stage c, cig takes 0.94 of Lua 5.4's time over 18 programs and 0.45 of CPython 3.12's, faster on 20 of 21; cig run, with no compiling, takes 0.62 of CPython's, faster on 19 of 21; a compiled hello runs start to exit in 2.0 ms, CPython's in 7.7 ms and Node's in 48.8 ms" width="820">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/start-up.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/start-up-light.svg">
    <img src="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/start-up.svg" alt="hello, from start to exit, median milliseconds: Lua 5.4 1.6, Rust 1.6, LuaJIT 2.1 1.6, cig compiled at stage c 2.0, cig run 2.4, CPython 3.12 7.7, Node 18 48.8" width="820">
  </picture>
</p>

These are from 26 November, four weeks before the releases that have it all: cig-script 1.26.0 and cig-compile 0.6.0. What has come since is in [the lab](#lab). `cig run` runs a script on its bytecode VM there and takes 1.36 times Lua 5.4's time, where the interpreter before it took 3.15. LuaJIT is still ahead: a stage c program takes 1.79 times its time, and Rust's 3.12 times over the six programs Rust has. The VM work after them is [cig-script#243](https://github.com/otmof-ops/cig-script/issues/243).

<p align="center"><a href="https://github.com/otmof-ops/cig-script/blob/main/docs/BENCHMARKS-2026-11-26.md"><img src="https://img.shields.io/badge/READ_THE_PAPER-0d1117?style=for-the-badge&logo=readthedocs&logoColor=f97316" alt="read the benchmark paper"/></a></p>

---

<a name="tools"></a>
## :toolbox: `$ ls ~/tools`

<p align="center">
  <a href="https://github.com/otmof-ops/vidpull"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/pin-vidpull.svg"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/pin-vidpull-light.svg"><img src="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/pin-vidpull.svg" alt="vidpull" width="48%"></picture></a>
  <a href="https://github.com/otmof-ops/briefkit"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/pin-briefkit.svg"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/pin-briefkit-light.svg"><img src="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/pin-briefkit.svg" alt="briefkit" width="48%"></picture></a>
  <a href="https://github.com/otmof-ops/nudge"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/pin-nudge.svg"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/pin-nudge-light.svg"><img src="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/pin-nudge.svg" alt="nudge" width="48%"></picture></a>
  <a href="https://github.com/otmof-ops/mosaic-wallpaper"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/pin-mosaic-wallpaper.svg"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/pin-mosaic-wallpaper-light.svg"><img src="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/pin-mosaic-wallpaper.svg" alt="mosaic-wallpaper" width="48%"></picture></a>
  <a href="https://github.com/otmof-ops/hw-temp-monitor"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/pin-hw-temp-monitor.svg"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/pin-hw-temp-monitor-light.svg"><img src="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/pin-hw-temp-monitor.svg" alt="hw-temp-monitor" width="48%"></picture></a>
</p>

---

<a name="releases"></a>
## :rocket: `$ gh release list --limit 7`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/releases.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/releases-light.svg">
    <img src="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/releases.svg" alt="the newest releases across these repositories" width="60%">
  </picture>
</p>

---

<a name="toolchain"></a>
## :hammer_and_wrench: `$ which cargo python3 bash`

<p align="center">
  <img src="https://skillicons.dev/icons?i=rust,python,bash,linux,ubuntu,git,github,githubactions,md&perline=9&theme=dark" alt="Rust, Python, Bash, Linux, Ubuntu, Git, GitHub, GitHub Actions, Markdown"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Cargo-0d1117?style=for-the-badge&logo=rust&logoColor=f97316" alt="Cargo"/>
  <img src="https://img.shields.io/badge/Textual_TUI-0d1117?style=for-the-badge&logo=python&logoColor=f97316" alt="Textual TUI"/>
  <img src="https://img.shields.io/badge/Static_binaries-0d1117?style=for-the-badge&logo=linux&logoColor=f97316" alt="static binaries"/>
  <img src="https://img.shields.io/badge/Build_attestations-0d1117?style=for-the-badge&logo=githubactions&logoColor=f97316" alt="build attestations"/>
  <img src="https://img.shields.io/badge/CycloneDX_SBOMs-0d1117?style=for-the-badge&logo=owasp&logoColor=f97316" alt="CycloneDX SBOMs"/>
</p>

---

<a name="stats"></a>
## :chart_with_upwards_trend: `$ git log --stat`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/stats.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/stats-light.svg">
    <img src="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/stats.svg" alt="GitHub stats for otmof-ops" width="57%">
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/languages.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/languages-light.svg">
    <img src="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/languages.svg" alt="languages in public repositories" width="40%">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com?user=otmof-ops&hide_border=true&background=0d1117&ring=c2410c&fire=f97316&currStreakLabel=f97316&sideLabels=c9d1d9&dates=8b949e&currStreakNum=ffffff&sideNums=ffffff&stroke=30363d">
    <source media="(prefers-color-scheme: light)" srcset="https://streak-stats.demolab.com?user=otmof-ops&hide_border=true&background=ffffff&ring=ea580c&fire=ea580c&currStreakLabel=c2410c&sideLabels=1f2328&dates=59636e&currStreakNum=1f2328&sideNums=1f2328&stroke=d0d7de">
    <img src="https://streak-stats.demolab.com?user=otmof-ops&hide_border=true&background=0d1117&ring=c2410c&fire=f97316&currStreakLabel=f97316&sideLabels=c9d1d9&dates=8b949e&currStreakNum=ffffff&sideNums=ffffff&stroke=30363d" alt="contribution streak">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/snake.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/snake-light.svg">
    <img src="https://raw.githubusercontent.com/otmof-ops/otmof-ops/output/snake.svg" alt="a snake eating the contribution graph" width="100%">
  </picture>
</p>

---

<a name="rules"></a>
## :scroll: `$ cat rules.txt`

```text
01  nothing real happens unless you burn.
02  write it down before it happens. then put it back, or say up front that you can't.
03  a dry run is a promise: on the same inputs, the real run does exactly that.
04  when it says no, say which kind of no, and where to look.
05  measure, don't guess. then check the number twice.
```

> [!WARNING]
> ~~move fast and break things~~ &nbsp;move deliberately and keep the journal.

---

<p align="center">
  <a href="https://github.com/otmof-ops?tab=repositories"><img src="https://img.shields.io/badge/SEE_ALL_REPOS-0d1117?style=for-the-badge&logo=github&logoColor=f97316" alt="all repositories"/></a>
  <a href="#top"><img src="https://img.shields.io/badge/BACK_TO_TOP-0d1117?style=for-the-badge&logo=githubactions&logoColor=c2410c" alt="back to top"/></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://capsule-render.vercel.app/api?type=waving&color=0:f97316%2C30:c2410c%2C65:431407%2C100:0d1117&height=130&section=footer">
  <source media="(prefers-color-scheme: light)" srcset="https://capsule-render.vercel.app/api?type=waving&color=0:c2410c%2C45:f97316%2C100:fdba74&height=130&section=footer">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:f97316%2C30:c2410c%2C65:431407%2C100:0d1117&height=130&section=footer" alt="" width="100%">
</picture>
