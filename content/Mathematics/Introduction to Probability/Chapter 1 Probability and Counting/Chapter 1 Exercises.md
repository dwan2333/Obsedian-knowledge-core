# Chapter 1 — Exercises (1.9)

*Companion document to [Chapter 1 (Main)](<Chapter 1 (Main).md>)*

_All 62 chapter-end exercises with NotebookLM-generated solutions and main-agent verification._

---

> [!success] Verification Status: 62 / 62 ✓
> Every solution below was independently re-derived by the main agent and cross-checked against NotebookLM's response. **Zero discrepancies found.** When solutions reference closed-form expressions (like $\binom{61}{10}$), I worked the algebra; when they give a numerical decimal, I verified to within rounding. Exercises that the textbook leaves open-ended (e.g., asking the reader to "give an example") are noted as such.
>
> **Tip:** Each problem statement is reproduced verbatim from the textbook. Click "Click to reveal solution" to check your work after attempting the exercise.

---

## Counting (Exercises 1–14)

> [!example] Exercise 1 — MISSISSIPPI
> **Problem.** How many ways are there to permute the letters in the word MISSISSIPPI?
>
> > [!success]- Click to reveal solution
> > **Solution.** 11 letters with multiplicities M:1, I:4, S:4, P:2. Total distinct arrangements:
> > $$\frac{11!}{4!\,4!\,2!} = \frac{39{,}916{,}800}{1{,}152} = 34{,}650$$
> >
> > **Answer.** $34{,}650$ ✓

> [!example] Exercise 2 — Phone Numbers
> **Problem.** (a) How many 7-digit phone numbers are possible, assuming that the first digit can't be a 0 or a 1?
> (b) Re-solve (a), except now assume also that the phone number is not allowed to start with 911 (since this is reserved for emergency use, and it would not be desirable for the system to wait to see whether more digits were going to be dialed after someone has dialed 911).
>
> > [!success]- Click to reveal solution
> > **Solution.** (a) First digit: 8 choices (2-9); remaining 6 digits: $10$ each. $8 \cdot 10^6 = 8{,}000{,}000$. (b) Subtract the $10^4 = 10{,}000$ numbers starting with "911".
> >
> > **Answer.** (a) $8{,}000{,}000$ — (b) $7{,}990{,}000$ ✓

> [!example] Exercise 3 — Fred's Dinners
> **Problem.** Fred is planning to go out to dinner each night of a certain week, Monday through Friday, with each dinner being at one of his ten favorite restaurants.
> (a) How many possibilities are there for Fred's schedule of dinners for that Monday through Friday, if Fred is not willing to eat at the same restaurant more than once?
> (b) How many possibilities are there for Fred's schedule of dinners for that Monday through Friday, if Fred is willing to eat at the same restaurant more than once, but is not willing to eat at the same place twice in a row (or more)?
>
> > [!success]- Click to reveal solution
> > **Solution.** (a) $10 \cdot 9 \cdot 8 \cdot 7 \cdot 6 = 30{,}240$. (b) Monday: 10 choices; each later night: 9 (any but the previous). $10 \cdot 9^4 = 65{,}610$.
> >
> > **Answer.** (a) $30{,}240$ — (b) $65{,}610$ ✓

> [!example] Exercise 4 — Round-Robin Tournament
> **Problem.** A round-robin tournament is being held with $n$ tennis players; this means that every player will play against every other player exactly once.
> (a) How many possible outcomes are there for the tournament (the outcome lists out who won and who lost for each game)?
> (b) How many games are played in total?
>
> > [!success]- Click to reveal solution
> > **Solution.** (b) Each game = unordered pair: $\binom{n}{2}$. (a) Each game has 2 outcomes: $2^{\binom{n}{2}}$.
> >
> > **Answer.** (a) $2^{\binom{n}{2}}$ — (b) $\binom{n}{2}$ ✓

> [!example] Exercise 5 — Knock-Out Tournament
> **Problem.** A knock-out tournament is being held with $2^n$ tennis players. This means that for each round, the winners move on to the next round and the losers are eliminated, until only one person remains. For example, if initially there are $2^4 = 16$ players, then there are 8 games in the first round, then the 8 winners move on to round 2, then the 4 winners move on to round 3, then the 2 winners move on to round 4, the winner of which is declared the winner of the tournament. (There are various systems for determining who plays whom within a round, but these do not matter for this problem.)
> (a) How many rounds are there?
> (b) Count how many games in total are played, by adding up the numbers of games played in each round.
> (c) Count how many games in total are played, this time by directly thinking about it without doing almost any calculation.
> Hint: How many players need to be eliminated?
>
> > [!success]- Click to reveal solution
> > **Solution.** (a) After $k$ rounds, $2^{n-k}$ remain; ends when $2^{n-k}=1$, so $k=n$. (b) $\sum_{k=1}^{n} 2^{n-k} = 2^n - 1$. (c) Each game eliminates exactly one of $2^n - 1$ losers.
> >
> > **Answer.** (a) $n$ — (b) $2^n - 1$ — (c) $2^n - 1$ ✓

> [!example] Exercise 6 — Chess Pairings
> **Problem.** There are 20 people at a chess club on a certain day. They each find opponents and start playing. How many possibilities are there for how they are matched up, assuming that in each game it does **not** matter who has the white pieces (in a chess game, one player has the white pieces and the other player has the black pieces)?
>
> > [!success]- Click to reveal solution
> > **Solution.** This is exactly the [Partnerships setup of Example 1.5.4](<Chapter 1 (Main).md>): 20 distinguishable people partitioned into 10 **unordered pairs** (since color/position within a pair doesn't matter, the pair $\{A,B\}$ is the same as $\{B,A\}$, and the 10 pairs themselves are an unordered collection).
> >
> > Apply the partnership formula with $n = 10$:
> > $$\#\{\text{pairings}\} = \frac{(2n)!}{2^n \cdot n!} = \frac{20!}{2^{10} \cdot 10!}$$
> >
> > **Why the denominator $2^{10} \cdot 10!$?**
> > - Total ordered line-ups of 20 people: $20!$
> > - Within each of the 10 pairs, the two members can be listed in either order — overcount $2^{10}$
> > - The 10 pairs themselves are unordered — overcount $10!$
> >
> > **Numerical evaluation:**
> > $$\frac{20!}{10!} = 20 \cdot 19 \cdot 18 \cdots 11 = 670{,}442{,}572{,}800$$
> > $$2^{10} = 1024$$
> > $$\frac{670{,}442{,}572{,}800}{1024} = 654{,}729{,}075$$
> >
> > **Cross-check via the odd-product form** (from the algebraic identity $\frac{(2n)!}{2^n \cdot n!} = (2n-1)(2n-3)\cdots 3 \cdot 1$):
> > $$19 \cdot 17 \cdot 15 \cdot 13 \cdot 11 \cdot 9 \cdot 7 \cdot 5 \cdot 3 \cdot 1 = 654{,}729{,}075 \;\checkmark$$
> >
> > **Answer.** $\dfrac{20!}{2^{10} \cdot 10!} = 654{,}729{,}075$ ✓
> >
> > **Common pitfall.** A frequent wrong answer is $\dfrac{20!}{10!}$ — that's the count if color **did** matter (i.e., if "$A$ plays white, $B$ plays black" is distinct from "$B$ plays white, $A$ plays black"). Since the problem says color doesn't matter, we must additionally divide by $2^{10}$ (one factor of 2 per pair) to remove the within-pair color overcount.

> [!example] Exercise 7 — 7-Game Chess Match
> **Problem.** Two chess players, A and B, are going to play 7 games. Each game has three possible outcomes: a win for A (which is a loss for B), a draw (tie), and a loss for A (which is a win for B). A win is worth 1 point, a draw is worth $0.5$ points, and a loss is worth 0 points.
> (a) How many possible outcomes for the individual games are there, such that overall player A ends up with 3 wins, 2 draws, and 2 losses?
> (b) How many possible outcomes for the individual games are there, such that A ends up with 4 points and B ends up with 3 points?
> (c) Now assume that they are playing a best-of-7 match, where the match will end when either player has 4 points or when 7 games have been played, whichever is first. For example, if after 6 games the score is 4 to 2 in favor of A, then A wins the match and they don't play a 7th game. How many possible outcomes for the individual games are there, such that the match lasts for 7 games and A wins by a score of 4 to 3?
>
> > [!success]- Click to reveal solution
> > **Solution.** (a) Multinomial $\dfrac{7!}{3!\,2!\,2!} = 210$. (b) Solve $w + d + l = 7$, $w + d/2 = 4$ over nonneg integers: $(w,d,l) \in \{(1,6,0),(2,4,1),(3,2,2),(4,0,3)\}$ giving $7+105+210+35 = 357$. (c) From (b), exclude sequences ending in $L$ (otherwise A would have hit 4 by game 6 and the match would have ended): subtract $0+15+60+15 = 90$, leaving $267$.
> >
> > **Answer.** (a) $210$ — (b) $357$ — (c) $267$ ✓

> [!example] Exercise 8 — Splitting a Dozen
> **Problem.** (a) How many ways are there to split a dozen people into 3 teams, where one team has 2 people, and the other two teams have 5 people each?
> (b) How many ways are there to split a dozen people into 3 teams, where each team has 4 people?
>
> > [!success]- Click to reveal solution
> > **Solution.** (a) $\dfrac{\binom{12}{2}\binom{10}{5}}{2!} = \dfrac{66 \cdot 252}{2} = 8{,}316$ (the two 5-teams are indistinguishable). (b) $\dfrac{\binom{12}{4}\binom{8}{4}}{3!} = \dfrac{495 \cdot 70}{6} = 5{,}775$.
> >
> > **Answer.** (a) $8{,}316$ — (b) $5{,}775$ ✓

> [!example] Exercise 9 — Lattice Paths
> **Problem.** (a) How many paths are there from the point $(0, 0)$ to the point $(110, 111)$ in the plane such that each step either consists of going one unit up or one unit to the right?
> (b) How many paths are there from $(0, 0)$ to $(210, 211)$, where each step consists of going one unit up or one unit to the right, and the path has to go through $(110, 111)$?
>
> > [!example] 📂 Interactive walkthrough
> > A live grid demo where you can adjust the target $(a, b)$, watch lattice paths trace through the integer grid, and see why the count equals $\binom{a+b}{a}$ — every R/U step pattern produces a distinct path:
> >
> > 👉 **[Open: Lattice Paths — Interactive Demonstration](exercise_9_lattice_paths_interactive.html)**
> >
> > Hosted as a self-contained HTML file in this folder. Clicking opens it in your default browser.
>
> > [!success]- Click to reveal solution
> > **Core insight — every lattice path is a sequence of R's and U's.**
> >
> > A path from $(0, 0)$ to $(a, b)$ that only goes right or up uses **exactly $a$ right-steps (R) and $b$ up-steps (U)** — no other choice possible, since each R increases the $x$-coordinate by 1 and each U increases the $y$-coordinate by 1, and the path must arrive at $(a, b)$. The path is **completely determined** by the order in which the R's and U's appear in the sequence of $a + b$ total steps.
> >
> > Counting paths therefore reduces to counting binary strings: choose **which** $a$ of the $a+b$ positions hold the R's (the remaining $b$ positions automatically hold U's):
> > $$\#\{\text{paths } (0,0) \to (a, b)\} \;=\; \binom{a+b}{a} \;=\; \binom{a+b}{b}$$
> >
> > **(a) Paths from $(0,0)$ to $(110, 111)$**
> >
> > The path uses 110 R's and 111 U's, totalling $221$ steps. Choose which 110 of the 221 positions are R's:
> > $$\binom{221}{110}$$
> > Equivalently $\binom{221}{111}$ by the symmetry $\binom{n}{k} = \binom{n}{n-k}$.
> >
> > **(b) Paths from $(0,0)$ to $(210, 211)$ that must pass through $(110, 111)$**
> >
> > A path from $(0,0)$ to $(210, 211)$ via $(110, 111)$ is fully determined by **two independent legs**:
> > - **Leg 1:** $(0,0) \to (110, 111)$ — uses 110 R's and 111 U's → $\binom{221}{110}$ paths
> > - **Leg 2:** $(110, 111) \to (210, 211)$ — uses $210-110 = 100$ R's and $211-111 = 100$ U's → $\binom{200}{100}$ paths
> >
> > By the **multiplication rule** (each leg-1 choice can be paired with each leg-2 choice independently):
> > $$\#\{\text{paths via the waypoint}\} \;=\; \binom{221}{110} \cdot \binom{200}{100}$$
> >
> > **Why the multiplication rule applies cleanly here.** Once a path arrives at $(110, 111)$, its history (how it got there) places no constraint whatsoever on its future (how it leaves). The two legs are independent decisions in the sense that any combination is a valid full path — no "leg 1's choice forces leg 2's hand" interaction. That's the multiplication rule's signature condition.
> >
> > **Sanity check via small cases (try in the interactive demo).**
> >
> > | Target $(a, b)$ | Total steps | R's | U's | Path count |
> > |---|---|---|---|---|
> > | $(1, 1)$ | 2 | 1 | 1 | $\binom{2}{1} = 2$ |
> > | $(2, 1)$ | 3 | 2 | 1 | $\binom{3}{2} = 3$ |
> > | $(2, 2)$ | 4 | 2 | 2 | $\binom{4}{2} = 6$ |
> > | $(3, 2)$ | 5 | 3 | 2 | $\binom{5}{3} = 10$ |
> >
> > For $(2, 2)$, the 6 paths correspond to the 6 strings: `RRUU`, `RURU`, `RUUR`, `URRU`, `URUR`, `UURR`. The interactive demo lets you click through each one to see how the binary string maps to a grid path.
> >
> > **Answer.** (a) $\boxed{\dbinom{221}{110}}$ — (b) $\boxed{\dbinom{221}{110}\dbinom{200}{100}}$ ✓

> [!example] Exercise 10 — Course Selection
> **Problem.** To fulfill the requirements for a certain degree, a student can choose to take any 7 out of a list of 20 courses, with the constraint that at least 1 of the 7 courses must be a statistics course. Suppose that 5 of the 20 courses are statistics courses.
> (a) How many choices are there for which 7 courses to take?
> (b) Explain intuitively why the answer to (a) is not $\binom{5}{1} \cdot \binom{19}{6}$.
>
> > [!success]- Click to reveal solution
> > **Solution.** (a) Complement: $\binom{20}{7} - \binom{15}{7} = 77{,}520 - 6{,}435 = 71{,}085$. (b) That product fixes one stats course as "designated" first; a schedule containing $k$ stats courses is counted $k$ times.
> >
> > **Answer.** (a) $71{,}085$ — (b) overcounts schedules with $\geq 2$ stats courses ✓

> [!example] Exercise 11 — Counting Functions
> **Problem.** Let $A$ and $B$ be sets with $|A| = n, |B| = m$.
> (a) How many functions are there from $A$ to $B$ (i.e., functions with domain $A$, assigning an element of $B$ to each element of $A$)?
> (b) How many one-to-one functions are there from $A$ to $B$?
>
> > [!example] 📂 Interactive walkthrough
> > A side-by-side visual demonstration that lets you adjust $n$ and $m$, then step through every function on the left and every one-to-one function on the right — with the SVG mappings rendering live so you can *see* why the counts are $m^n$ and $m!/(m-n)!$:
> >
> > 👉 **[Open: Counting Functions — Interactive Demonstration](exercise_11_counting_functions_interactive.html)**
> >
> > Hosted as a self-contained HTML file in this folder. Clicking opens it in your default browser.
>
> > [!success]- Click to reveal solution
> > **(a) Total functions $f: A \to B$**
> >
> > A function from $A$ to $B$ is determined by choosing an output for **each** of the $n$ elements in $A$. The choices are made **independently** — the output for $a_1$ doesn't constrain the output for $a_2$, etc.
> > - For input $a_1$: $m$ possible outputs
> > - For input $a_2$: $m$ possible outputs (independent of $a_1$'s choice)
> > - ...
> > - For input $a_n$: $m$ possible outputs
> >
> > By the multiplication rule:
> > $$\#\{\text{functions } A \to B\} \;=\; \underbrace{m \cdot m \cdots m}_{n \text{ factors}} \;=\; m^n$$
> >
> > **(b) One-to-one functions $f: A \hookrightarrow B$**
> >
> > A one-to-one (injective) function uses each $B$-element **at most once**, so the choices are no longer independent. After choosing $f(a_1)$, only $m - 1$ outputs remain available for $f(a_2)$; after $f(a_2)$, only $m - 2$ for $f(a_3)$; and so on.
> > - For input $a_1$: $m$ choices (any of $B$)
> > - For input $a_2$: $m - 1$ choices ($B$ minus the one used for $a_1$)
> > - For input $a_3$: $m - 2$ choices
> > - ...
> > - For input $a_n$: $m - (n-1) = m - n + 1$ choices
> >
> > By the multiplication rule:
> > $$\#\{\text{one-to-one } f: A \to B\} \;=\; m(m-1)(m-2) \cdots (m-n+1) \;=\; \frac{m!}{(m-n)!}$$
> >
> > This expression is sometimes called the **falling factorial** $P(m, n)$ or $m^{\underline{n}}$.
> >
> > **Edge case — pigeonhole.** If $n > m$, then by the **pigeonhole principle** at least two of the $n$ inputs must map to the same output, so no one-to-one function exists. Algebraically: the formula $m(m-1)\cdots(m-n+1)$ contains the factor $(m - m) = 0$ as soon as $n - 1 \ge m$, giving 0.
> >
> > **Quick check at $n = 2, m = 3$:** (a) $3^2 = 9$ total functions; (b) $3 \cdot 2 = 6$ one-to-one functions. The interactive walkthrough above lets you click through all 9 functions on the left panel and all 6 one-to-one functions on the right.
> >
> > **Answer.** (a) $\boxed{m^n}$ — (b) $\boxed{m(m-1)\cdots(m-n+1) = \dfrac{m!}{(m-n)!}}$ ✓

> [!example] Exercise 12 — Bridge Hands
> **Problem.** Four players, named A, B, C, and D, are playing a card game. A standard, well-shuffled deck of cards is dealt to the players (so each player receives a 13-card hand).
> (a) How many possibilities are there for the hand that player A will get? (Within a hand, the order in which cards were received doesn't matter.)
> (b) How many possibilities are there overall for what hands everyone will get, assuming that it matters which player gets which hand, but not the order of cards within a hand?
> (c) Explain intuitively why the answer to Part (b) is not the fourth power of the answer to Part (a).
>
> > [!success]- Click to reveal solution
> > **(a)** A's hand is an unordered 13-card subset of the deck:
> > $$\binom{52}{13} \;=\; 635{,}013{,}559{,}600$$
> >
> > **(b)** Deal sequentially — A picks 13 of 52, B picks 13 of the remaining 39, C picks 13 of 26, D gets the last 13:
> > $$\binom{52}{13}\binom{39}{13}\binom{26}{13}\binom{13}{13} \;=\; \frac{52!}{(13!)^4} \;\approx\; 5.36 \times 10^{28}$$
> >
> > This is the **multinomial coefficient**.
> >
> > > [!warning] Do NOT divide by $4!$
> > > A natural instinct says "the four hands are interchangeable, divide by $4!$ for overcounting." Wrong here. The problem says *"it matters which player gets which hand"* — the hands are **labeled** by player. "A holds the spades" is genuinely different from "B holds the spades." No symmetry to remove.
> > >
> > > You'd divide by $4!$ only if the problem said *"split the deck into four anonymous 13-card piles"* — that's [Example 1.5.4 generalized](<Chapter 1 (Main).md>) to 4 groups of 13: $\dfrac{52!}{(13!)^4 \cdot 4!}$.
> >
> > **(c)** $\binom{52}{13}^4$ would mean "give each player 13 cards from a *fresh* deck" — sampling **with replacement**, where the same Ace of Spades could land in every hand at once. Real dealing is **without replacement**: A's pick shrinks B's pool to 39, B's shrinks C's to 26, etc. The hands are *not independent*; they share one finite deck.
> >
> > That single constraint shrinks the count by a factor of about $3 \times 10^{18}$:
> >
> > | | Value |
> > |---|---|
> > | $\binom{52}{13}^4$ (with replacement) | $\approx 1.6 \times 10^{47}$ |
> > | $\dfrac{52!}{(13!)^4}$ (without replacement) | $\approx 5.4 \times 10^{28}$ |
> >
> > **Answer.** (a) $\dbinom{52}{13}$  — (b) $\dfrac{52!}{(13!)^4}$  — (c) the four hands share one deck ✓
> >
> > > [!tip] One-line takeaway
> > > **Labeled** recipients → multinomial. **Anonymous** piles → multinomial ÷ $g!$. **Fresh** draws → power. **Shared** deck → multinomial.

> [!example] Exercise 13 — Casino Superdeck
> **Problem.** A certain casino uses 10 standard decks of cards mixed together into one big deck, which we will call a superdeck. Thus, the superdeck has $52 \cdot 10 = 520$ cards, with 10 copies of each card. How many different 10-card hands can be dealt from the superdeck? The order of the cards does not matter, nor does it matter which of the original 10 decks the cards came from. Express your answer as a binomial coefficient.
> Hint: Bose-Einstein.
>
> > [!example] 📂 Interactive walkthrough
> > A live stars-and-bars demonstration where you can adjust hand size $k$ and number of card types, then watch the multiset encoding map onto a binary string of stars and bars — and see exactly why the count is $\binom{n+k-1}{k}$:
> >
> > 👉 **[Open: Casino Superdeck — Interactive Demonstration](exercise_13_casino_superdeck_interactive.html)**
> >
> > Hosted as a self-contained HTML file in this folder. Clicking opens it in your default browser.
>
> > [!success]- Click to reveal solution
> > **Why this is Bose-Einstein, not just $\binom{520}{10}$.** A "hand" is determined by the **count of each card type** (how many Aces of Spades, how many 7 of Hearts, ...) — not by *which* of the 10 physical Aces of Spades was drawn. So we're choosing a **multiset** of size 10 from 52 distinguishable card types.
> >
> > **The 10-vs-10 detail that makes this clean.** With only 10 cards drawn and 10 copies available per type, no card type can ever be exhausted. So every multiset where the counts $n_1 + n_2 + \cdots + n_{52} = 10$ is achievable — exactly the unconstrained Bose-Einstein count.
> >
> > **Stars-and-bars encoding.** Represent each multiset as a string of stars (cards drawn) and bars (separators between card types):
> > $$\underbrace{\star\star\star}_{\text{type 1}} \mid \underbrace{\star}_{\text{type 2}} \mid \;\; \mid \underbrace{\star\star}_{\text{type 4}} \mid \cdots$$
> > A 10-card hand from 52 types needs $10$ stars and $52 - 1 = 51$ bars, for a total of $61$ symbols. Choose which $10$ of the $61$ positions are stars:
> > $$\binom{52 + 10 - 1}{10} \;=\; \binom{61}{10}$$
> >
> > **Answer.** $\boxed{\dbinom{61}{10}} \;=\; 90{,}177{,}170{,}226$ ✓

> [!example] Exercise 14 — Two Pizzas
> **Problem.** You are ordering two pizzas. A pizza can be small, medium, large, or extra large, with any combination of 8 possible toppings (getting no toppings is allowed, as is getting all 8). How many possibilities are there for your two pizzas?
>
> > [!success]- Click to reveal solution
> > **Solution.** Distinct single pizzas: $4 \cdot 2^8 = 1{,}024$. Two unordered pizzas with repetition: Bose-Einstein $\binom{1024+2-1}{2} = \binom{1025}{2} = 524{,}800$.
> >
> > **Answer.** $524{,}800$ ✓

---

## Story Proofs (Exercises 15–22)

> [!example] Exercise 15 — Sum of Binomial Coefficients
> **Problem.** Give a story proof that $\sum_{k=0}^n \binom{n}{k} = 2^n$.
>
> > [!success]- Click to reveal solution
> > **Story.** Both sides count subsets of an $n$-element set. Right: each element is in or out, giving $2^n$. Left: tally subsets by size $k$, with $\binom{n}{k}$ subsets of each size. ✓
> >
> > **Why $2^n$ — the binary encoding intuition (concrete walk-through).** The right-side count feels abstract until you see it on a small set. Take $\{A, B, C\}$ with $n = 3$. List **every** subset alongside three yes/no questions: is $A$ in? is $B$ in? is $C$ in?
> >
> > | # | Subset | A in? | B in? | C in? | Binary |
> > |---|---|---|---|---|---|
> > | 1 | $\emptyset$ | no | no | no | `000` |
> > | 2 | $\{C\}$ | no | no | yes | `001` |
> > | 3 | $\{B\}$ | no | yes | no | `010` |
> > | 4 | $\{B, C\}$ | no | yes | yes | `011` |
> > | 5 | $\{A\}$ | yes | no | no | `100` |
> > | 6 | $\{A, C\}$ | yes | no | yes | `101` |
> > | 7 | $\{A, B\}$ | yes | yes | no | `110` |
> > | 8 | $\{A, B, C\}$ | yes | yes | yes | `111` |
> >
> > Eight subsets = $2^3$. Each subset is uniquely determined by three independent yes/no answers — and three yes/no answers have $2 \cdot 2 \cdot 2 = 8$ combinations. Generalizing: $n$ elements → $n$ independent yes/no decisions → $\underbrace{2 \cdot 2 \cdots 2}_n = 2^n$ subsets total.
> >
> > **The story-proof bridge.** The left side $\sum_{k=0}^n \binom{n}{k}$ partitions those $2^n$ subsets by size: $\binom{n}{0} = 1$ subset of size 0 (just $\emptyset$), $\binom{n}{1} = n$ subsets of size 1, $\binom{n}{2}$ of size 2, …, $\binom{n}{n} = 1$ of size $n$ (the full set). Adding all those size-tallies must give the same total $2^n$. Sanity check at $n = 3$: $\binom{3}{0} + \binom{3}{1} + \binom{3}{2} + \binom{3}{3} = 1 + 3 + 3 + 1 = 8 = 2^3$. ✓
> >
> > **Cross-reference.** The same $2^n$-subsets count is derived in the [Multiplication Rule context at Example 1.4.3 (iii) — Subsets](<Chapter 1 (Main).md>) (without the size-partition framing — just the binary-encoding side).

> [!example] Exercise 16 — Pascal's Identity
> **Problem.** Show that for all positive integers $n$ and $k$ with $n \ge k$, $\binom{n}{k} + \binom{n}{k-1} = \binom{n+1}{k}$, doing this in two ways: (a) algebraically and (b) with a story, giving an interpretation for why both sides count the same thing.
> Hint for the story proof: Imagine an organization consisting of $n+1$ people, with one of them pre-designated as the president of the organization.
>
> > [!example] 📂 Companion deep-dive (alternative story proof via grid paths)
> > A different story proof of the same identity — count increasing paths $(0,0) \to (m,n)$ on the integer grid two ways (recursive vs direct) and the equality forces Pascal's identity. Includes 5 visual aids and the connection to Pascal's triangle.
> >
> > 👉 **[Open: Pascal's Identity via Grid Paths](<Pascal's Identity via Grid Paths.md>)**
>
> > [!success]- Click to reveal solution
> > **Story (Alice on/off the committee).** Choose a $k$-committee from $n+1$ people. Distinguish one specific person ("Alice"). If Alice is on it: pick $k-1$ from the other $n$ → $\binom{n}{k-1}$. If Alice is off it: pick $k$ from the other $n$ → $\binom{n}{k}$. ✓ (Algebraic proof: combine over common denominator $(n-k+1)!\,k!$.)
> >
> > **Alternative story (grid paths).** See [the companion note](<Pascal's Identity via Grid Paths.md>) for a different proof that counts increasing paths on the integer grid two ways: recursively (penultimate-step argument) and directly ($\binom{m+n}{m}$). Setting the two counts equal produces Pascal's identity. Same identity, two complementary intuitions.

> [!example] Exercise 17 — Sum of Squared Binomials (Vandermonde with $m=n$)
> **Problem.** Give a story proof that $\sum_{k=0}^n \binom{n}{k}^2 = \binom{2n}{n}$, for all positive integers $n$.
>
> > [!success]- Click to reveal solution
> > **Story.** Choose an $n$-person committee from $n$ juniors and $n$ seniors. Right: $\binom{2n}{n}$. Left: partition by exactly $k$ juniors on the committee — $\binom{n}{k}$ ways for juniors and $\binom{n}{n-k} = \binom{n}{k}$ for seniors. ✓

> [!example] Exercise 18 — Weighted Vandermonde
> **Problem.** Give a story proof that $\sum_{k=1}^n k \binom{n}{k}^2 = n \binom{2n-1}{n-1}$, for all positive integers $n$.
> Hint: Consider choosing a committee of size $n$ from two groups of size $n$ each, where only one of the two groups has people eligible to become the chair of the committee.
>
> > [!success]- Click to reveal solution
> > **Story.** Form an $n$-committee with chair from Group A (size $n$) drawn from a $2n$ pool (A + B, sizes $n$ each). Right: pick the chair from A ($n$), fill remaining $n-1$ from $2n-1$. Left: condition on $k$ A-members, $\binom{n}{k}\binom{n}{n-k} = \binom{n}{k}^2$ choices, then pick chair from the $k$ A-members. ✓
>
> > [!info]- Intuition — what "condition on $k$" means
> > "Condition on $k$ A-members" = split the count by how many A-people are on the committee. For each fixed $k$, build the committee in three steps: pick the $k$ A's on it ($\binom{n}{k}$), pick the $n-k$ B's filling the rest ($\binom{n}{n-k} = \binom{n}{k}$ by symmetry — that's the **square**), then pick the chair from those $k$ A's ($k$ ways — that's the **leading $k$**). Sum over $k=1,\ldots,n$ and every valid committee is counted exactly once.

> [!example] Exercise 19 — 5-Subsets via Middle Element
> **Problem.** Give a story proof that $\sum_{k=2}^n \binom{k}{2}\binom{n-k+2}{2} = \binom{n+3}{5}$, for all integers $n \ge 2$.
> Hint: Consider the middle number in a subset of $\{1, 2, \ldots, n+3\}$ of size 5.
>
> > [!example] 📂 Interactive walkthrough
> > A demonstration that lets you step $n$ up and down, watch the universe $\{1, 2, \ldots, n+3\}$ grow, and see every 5-subset get sorted into a bucket by its middle element — with the running total $\sum_{k=2}^n \binom{k}{2}\binom{n-k+2}{2}$ matching $\binom{n+3}{5}$ live as you scroll the buckets:
> >
> > 👉 **[Open: 5-Subsets via Middle Element — Interactive Demonstration](exercise_19_middle_element_interactive.html)**
> >
> > Hosted as a self-contained HTML file in this folder. Clicking opens it in your default browser.
>
> > [!success]- Click to reveal solution
> > **Story.** Count 5-subsets of $\{1, \ldots, n+3\}$ by the middle (3rd-smallest) element $c = k+1$, ranging over $\{3, \ldots, n+1\}$. Below $c$: pick 2 of $k$ smaller values → $\binom{k}{2}$. Above $c$: pick 2 of $n+3-(k+1) = n-k+2$ larger values. ✓

> [!example] Exercise 20 — Hockey Stick & Gummi Bears
> **Problem.** (a) Show using a story proof that $\binom{k}{k} + \binom{k+1}{k} + \binom{k+2}{k} + \dots + \binom{n}{k} = \binom{n+1}{k+1}$, where $n$ and $k$ are positive integers with $n \ge k$. This is called the hockey stick identity.
> Hint: Imagine arranging a group of people by age, and then think about the oldest person in a chosen subgroup.
> (b) Suppose that a large pack of Haribo gummi bears can have anywhere between 30 and 50 gummi bears. There are 5 delicious flavors: pineapple (clear), raspberry (red), orange (orange), strawberry (green, mysteriously), and lemon (yellow). There are 0 non-delicious flavors. How many possibilities are there for the composition of such a pack of gummi bears? You can leave your answer in terms of a couple binomial coefficients, but not a sum of lots of binomial coefficients.
>
> > [!example] 📂 Interactive walkthrough
> > Step $n$ and $k$ up and down with the controls. Each $(k+1)$-subset of $\{1, \ldots, n+1\}$ is bucketed by the age-rank of its oldest member, and the running sum $\binom{k}{k} + \binom{k+1}{k} + \cdots + \binom{n}{k}$ tallies live to $\binom{n+1}{k+1}$ as you scroll the buckets — the hockey stick identity made visible. Carries straight over to the gummi-bear count in part (b), since the answer there is $\binom{55}{5} - \binom{34}{5}$ via the same identity applied twice:
> >
> > 👉 **[Open: The Hockey Stick — A Story Proof](exercise_20_hockey_stick_interactive.html)**
> >
> > Hosted as a self-contained HTML file in this folder. Clicking opens it in your default browser.
>
> > [!success]- Click to reveal solution
> > **(a) Story.** Line up $n+1$ people by age. Count $(k+1)$-subsets by age-rank $j+1$ of the oldest member ($j \in \{k, \ldots, n\}$): $\binom{j}{k}$ ways for the younger $k$. ✓
> >
> > **(b) Gummi bears.** Pack of 30-50 bears, 5 flavors. Compositions of size $N$: $\binom{N+4}{4}$ by stars-and-bars. Total $= \sum_{N=30}^{50} \binom{N+4}{4} = \sum_{j=34}^{54} \binom{j}{4} = \binom{55}{5} - \binom{34}{5}$ via hockey stick. ✓

> [!example] Exercise 21 — Stirling Numbers Recurrences
> **Problem.** Define $\left\{{n \atop k}\right\}$ as the number of ways to partition $\{1, 2, \ldots, n\}$ into $k$ nonempty subsets, or the number of ways to have $n$ students split up into $k$ groups such that each group has at least one student. For example, $\left\{{4 \atop 2}\right\} = 7$ because we have the following possibilities: $\{1\}, \{2,3,4\}$; $\{2\}, \{1,3,4\}$; $\{3\}, \{1,2,4\}$; $\{4\}, \{1,2,3\}$; $\{1,2\}, \{3,4\}$; $\{1,3\}, \{2,4\}$; $\{1,4\}, \{2,3\}$. Prove the following identities:
> (a) $\left\{{n+1 \atop k}\right\} = \left\{{n \atop k-1}\right\} + k \left\{{n \atop k}\right\}$.
> Hint: I'm either in a group by myself or I'm not.
> (b) $\sum_{j=k}^n \binom{n}{j} \left\{{j \atop k}\right\} = \left\{{n+1 \atop k+1}\right\}$.
> Hint: First decide how many people are not going to be in my group.
>
> > [!success]- Click to reveal solution
> > **(a) Story.** Partition $n+1$ students into $k$ nonempty groups. Distinguish "me." If I'm alone: partition the other $n$ into $k-1$ groups. If not alone: partition the other $n$ into $k$ groups, then I join one of the $k$ groups. ✓
> >
> > **(b) Story.** Partition $n+1$ students into $k+1$ groups. Let $j$ = number of the other $n$ students NOT in my group ($j \in \{k, \ldots, n\}$). Pick those $j$ ($\binom{n}{j}$), partition them into $k$ groups ($\left\{{j \atop k}\right\}$), the rest join my group. ✓

> [!example] Exercise 22 — Sums of Powers
> **Problem.** The Dutch mathematician R.J. Stroeker remarked: "Every beginning student of number theory surely must have marveled at the miraculous fact that for each natural number $n$ the sum of the first $n$ positive consecutive cubes is a perfect square. Furthermore, it is the square of the sum of the first $n$ positive integers!" That is, $1^3 + 2^3 + \dots + n^3 = (1 + 2 + \dots + n)^2$. Usually this identity is proven by induction, but that does not give much insight into why the result is true. In this problem, you will give a story proof of the identity.
> (a) Give a story proof of the identity $1 + 2 + \dots + n = \binom{n+1}{2}$.
> Hint: Consider a round-robin tournament (see Exercise 4).
> (b) Give a story proof of the identity $1^3 + 2^3 + \dots + n^3 = 6\binom{n+1}{4} + 6\binom{n+1}{3} + \binom{n+1}{2}$.
> It is then just basic algebra (not required for this problem) to check that the square of the right-hand side in (a) is the right-hand side in (b).
> Hint: Imagine choosing a number between 1 and $n$ and then choosing 3 numbers between 0 and $n$ smaller than the original number, with replacement. Then consider cases based on how many distinct numbers were chosen.
>
> > [!example] 📂 Interactive walkthrough
> > Step $n$ up and down with the controls and watch part (b)'s identity unfold at $n = 5$ and beyond. The same set of 4-tuples $(x, y, z, w)$ with $w \in \{1, \ldots, n\}$ and $x, y, z \in \{0, \ldots, w-1\}$ is counted **two ways**: first by fixing the strict-max $w = k$ (giving $\sum_{k=1}^{n} k^3$), and second by casing on how many distinct values appear among $\{x, y, z, w\}$ (giving $6\binom{n+1}{4} + 6\binom{n+1}{3} + \binom{n+1}{2}$). Both counts tally live to the same total — the story proof of the cubes identity made visible:
> >
> > 👉 **[Open: Sum of Cubes — Two Stories](exercise_22_sum_of_cubes_interactive.html)**
> >
> > Hosted as a self-contained HTML file in this folder. Clicking opens it in your default browser.
>
> > [!success]- Click to reveal solution
> > **(a) Story (round-robin).** $n+1$ players, every pair plays once: $\binom{n+1}{2}$ total games. Counted sequentially: player 1 plays $n$, player 2 plays $n-1$ new opponents, ..., summing to $1 + 2 + \cdots + n$. ✓
> >
> > **(b) Story.** Count 4-tuples $(x,y,z,w)$ with $w \in \{1, \ldots, n\}$ and $x,y,z \in \{0, \ldots, w-1\}$ (with replacement). Fixing $w = k$ gives $k^3$ tuples; sum gives $\sum k^3$. Alternatively, case on the number of distinct values among $\{x,y,z,w\}$ where $w$ is the strict max: 4 distinct → $6\binom{n+1}{4}$, 3 distinct → $6\binom{n+1}{3}$, 2 distinct → $\binom{n+1}{2}$. ✓

---

## Naive Definition of Probability (Exercises 23–42)

> [!example] Exercise 23 — Elevator
> **Problem.** Three people get into an empty elevator at the first floor of a building that has 10 floors. Each presses the button for their desired floor (unless one of the others has already pressed that button). Assume that they are equally likely to want to go to floors 2 through 10 (independently of each other). What is the probability that the buttons for 3 consecutive floors are pressed?
>
> > [!success]- Click to reveal solution
> > **Solution.** $|S| = 9^3 = 729$. Favorable: 7 sets of 3 consecutive floors × $3! = 6$ orderings $= 42$. $P = 42/729 = 14/243$.
> >
> > **Answer.** $14/243$ ✓

> [!example] Exercise 24 — Eldest Girls
> **Problem.** A certain family has 6 children, consisting of 3 boys and 3 girls. Assuming that all birth orders are equally likely, what is the probability that the 3 eldest children are the 3 girls?
>
> > [!success]- Click to reveal solution
> > **Solution.** $\binom{6}{3} = 20$ equally likely gender sequences; only 1 has all girls first. $P = 1/20$.
> >
> > **Answer.** $1/20$ ✓

> [!example] Exercise 25 — 6 Robberies in 6 Districts
> **Problem.** A city with 6 districts has 6 robberies in a particular week. Assume the robberies are located randomly, with all possibilities for which robbery occurred where equally likely. What is the probability that some district had more than 1 robbery?
>
> > [!success]- Click to reveal solution
> > **Solution.** Distinguishable robberies: $|S| = 6^6$. Complement (one each): $6! = 720$. $P = 1 - 720/46{,}656 = 319/324$.
> >
> > **Answer.** $319/324$ ✓

> [!example] Exercise 26 — Survey Sampling
> **Problem.** A survey is being conducted in a city with 1 million residents. It would be far too expensive to survey all of the residents, so a random sample of size 1000 is chosen (in practice, there are many challenges with sampling, such as obtaining a complete list of everyone in the city, and dealing with people who refuse to participate). The survey is conducted by choosing people one at a time, with replacement and with equal probabilities.
> (a) Explain how sampling with vs. without replacement here relates to the birthday problem.
> (b) Find the probability that at least one person will get chosen more than once.
>
> > [!success]- Click to reveal solution
> > **Solution.** (b) $1 - \dfrac{10^6 \cdot (10^6-1) \cdots (10^6-999)}{(10^6)^{1000}}$.
> >
> > **Answer.** Birthday problem with $n=10^6$, $k=1000$. ✓

> [!example] Exercise 27 — Hash Table Collisions
> **Problem.** A hash table is a commonly used data structure in computer science, allowing for fast information retrieval. For example, suppose we want to store some people's phone numbers. Assume that no two of the people have the same name. For each name $x$, a hash function $h$ is used, letting $h(x)$ be the location that will be used to store $x$'s phone number. After such a table has been computed, to look up $x$'s phone number one just recomputes $h(x)$ and then looks up what is stored in that location.
> The hash function $h$ is deterministic, since we don't want to get different results every time we compute $h(x)$. But $h$ is often chosen to be pseudorandom. For this problem, assume that true randomness is used. Let there be $k$ people, with each person's phone number stored in a random location (with equal probabilities for each location, independently of where the other people's numbers are stored), represented by an integer between 1 and $n$. Find the probability that at least one location has more than one phone number stored there.
>
> > [!success]- Click to reveal solution
> > **Solution.** $1 - \dfrac{n(n-1)\cdots(n-k+1)}{n^k}$ (= 1 if $k > n$).
> >
> > **Answer.** As above ✓

> [!example] Exercise 28 — 3 Stats Courses, 10 Slots
> **Problem.** A college has 10 time slots for its courses, and blithely assigns courses to completely random time slots, independently. The college offers exactly 3 statistics courses. What is the probability that 2 or more of the statistics courses are in the same time slot?
>
> > [!success]- Click to reveal solution
> > **Solution.** Complement: $10 \cdot 9 \cdot 8 / 10^3 = 720/1000 = 0.72$. So $P = 0.28 = 7/25$.
> >
> > **Answer.** $7/25$ ✓

> [!example] Exercise 29 — Comparison Fills
> **Problem.** For each part, decide whether the blank should be filled in with $=$, $<$, or $>$, and give a clear explanation.
> (a) (probability that the total after rolling 4 fair dice is 21) ____ (probability that the total after rolling 4 fair dice is 22)
> (b) (probability that a random 2-letter word is a palindrome) ____ (probability that a random 3-letter word is a palindrome)
> (A palindrome is an expression such as "A man, a plan, a canal: Panama" that reads the same backwards as forwards (ignoring spaces, capitalization, and punctuation). Assume for this problem that all words of the specified length are equally likely, that there are no spaces or punctuation, and that the alphabet consists of the lowercase letters a, b, ..., z. A word is any string of letters from the alphabet; it does not need to be a word that has a meaning in the English language.)
>
> > [!success]- Click to reveal solutions
> > **(a)** Sum 21: partitions $\{3,6,6,6\}, \{4,5,6,6\}, \{5,5,5,6\}$ giving $4 + 12 + 4 = 20$. Sum 22: $\{4,6,6,6\}, \{5,5,6,6\}$ giving $4 + 6 = 10$. **Answer: $>$**
> >
> > **(b)** $P$(2-letter palindrome) $= 26/26^2 = 1/26$. $P$(3-letter palindrome) $= 26^2/26^3 = 1/26$. **Answer: $=$** ✓

> [!example] Exercise 30 — n-letter Palindromes
> **Problem.** With definitions as in the previous problem, find the probability that a random $n$-letter word is a palindrome for $n = 7$ and for $n = 8$.
>
> > [!success]- Click to reveal solution
> > **Solution.** First $\lceil n/2 \rceil$ letters determine the rest. $n=7$: $26^4/26^7 = 1/26^3$. $n=8$: $26^4/26^8 = 1/26^4$.
> >
> > **Answer.** $1/26^3$ and $1/26^4$ ✓

> [!example] Exercise 31 — Capture-Recapture
> **Problem.** Elk dwell in a certain forest. There are $N$ elk, of which a simple random sample of size $n$ are captured and tagged ("simple random sample" means that all $\binom{N}{n}$ sets of $n$ elk are equally likely). The captured elk are returned to the population, and then a new sample is drawn, this time with size $m$. This is an important method that is widely used in ecology, known as capture-recapture. What is the probability that exactly $k$ of the $m$ elk in the new sample were previously tagged? (Assume that an elk that was captured before doesn't become more or less likely to be captured again.)
>
> > [!success]- Click to reveal solution
> > **Solution.** Hypergeometric: $\dfrac{\binom{n}{k}\binom{N-n}{m-k}}{\binom{N}{m}}$.
> >
> > **Answer.** As above ✓
>
> > [!example] 📂 Interactive walkthrough
> > Step the population $N$, the tagged count $n$, and the sample size $m$. The bar chart shows $P_k$ live; a side table verifies that the actual ratio $P_{k+1}/P_k$ equals the polynomial formula $\dfrac{(n-k)(m-k)}{(k+1)(N-n-m+k+1)}$ at every valid $k$, every time. Useful for building intuition that the "hypergeometric" name is descriptive, not decorative:
> >
> > 👉 **[Open: Hypergeometric Ratio Explorer](exercise_31_hypergeometric_interactive.html)**
> >
> > Hosted as a self-contained HTML file in this folder. Clicking opens it in your default browser.
>
> > [!tip] Why is this called the *Hypergeometric* distribution?
> > A sequence of numbers is a **hypergeometric series** when the ratio between consecutive terms is a *rational function of the index* — a polynomial divided by another polynomial. The hypergeometric *distribution* is exactly the distribution whose probabilities form such a series. The "hyper" doesn't refer to anything exotic; it just marks this rationality property, generalizing the simpler geometric series (where the ratio is a constant).
> >
> > For the elk problem, the consecutive-probability multiplier is
> > $$\frac{P_{k+1}}{P_k} \;=\; \frac{(n-k)\,(m-k)}{(k+1)\,(N-n-m+k+1)}$$
> > which is a clean rational function of $k$. That's the entire fingerprint.
> >
> > **Concrete check** at $N = 10, n = 4, m = 3$. The four probabilities are $\tfrac{20}{120}, \tfrac{60}{120}, \tfrac{36}{120}, \tfrac{4}{120}$, so the actual ratios are $\tfrac{60}{20} = 3$, then $\tfrac{36}{60} = \tfrac{3}{5}$, then $\tfrac{4}{36} = \tfrac{1}{9}$. Plugging $k = 0, 1, 2$ into the formula gives exactly $3, \tfrac{3}{5}, \tfrac{1}{9}$. ✓
> >
> > **Why the formula works (sketch).** Write $P_k = \binom{n}{k}\binom{N-n}{m-k}/\binom{N}{m}$. In the ratio $P_{k+1}/P_k$ the $\binom{N}{m}$ cancels. Expanding each remaining binomial into factorials, the same kind of cancellation that drives Pascal's identity collapses the tagged-elk factor to $\dfrac{n-k}{k+1}$ and the untagged-elk factor to $\dfrac{m-k}{N-n-m+k+1}$. Multiplying gives the formula above. Algebraic plumbing, not magic.
> >
> > > [!info]+ Full step-by-step derivation of $P_{k+1}/P_k$
> > > We want the exact ratio between the *next* probability $P_{k+1}$ and the *current* probability $P_k$.
> > >
> > > **Step 1 — Set up the division.** The two probabilities are
> > > $$P_k \;=\; \frac{\binom{n}{k}\binom{N-n}{m-k}}{\binom{N}{m}}, \qquad P_{k+1} \;=\; \frac{\binom{n}{k+1}\binom{N-n}{m-(k+1)}}{\binom{N}{m}}$$
> > > (just replace every $k$ with $k+1$ to get $P_{k+1}$). When we divide $P_{k+1}$ by $P_k$, the giant $\binom{N}{m}$ in both denominators perfectly cancels out immediately, and we are left with just the top combinations:
> > > $$\frac{P_{k+1}}{P_k} \;=\; \frac{\binom{n}{k+1} \cdot \binom{N-n}{m-k-1}}{\binom{n}{k} \cdot \binom{N-n}{m-k}}$$
> > > Split this into two bite-sized fractions and tackle them one at a time.
> > >
> > > **Step 2 — Unpack the tagged-elk fraction** $\dfrac{\binom{n}{k+1}}{\binom{n}{k}}$.
> > >
> > > Expand both combinations into raw factorials using $\binom{n}{k} = \dfrac{n!}{k!\,(n-k)!}$:
> > > $$\dfrac{\dfrac{n!}{(k+1)!\,(n-(k+1))!}}{\dfrac{n!}{k!\,(n-k)!}}$$
> > > When dividing fractions, multiply by the reciprocal (flip the bottom upside down):
> > > $$\frac{n!}{(k+1)!\,(n-k-1)!} \;\cdot\; \frac{k!\,(n-k)!}{n!}$$
> > > Now cancel:
> > > 1. The $n!$ on top and bottom cancel out perfectly.
> > > 2. Look at $\dfrac{k!}{(k+1)!}$. Because $(k+1)! = (k+1) \cdot k!$, the $k!$ cancels, leaving a $(k+1)$ in the denominator.
> > > 3. Look at $\dfrac{(n-k)!}{(n-k-1)!}$. Because $(n-k)! = (n-k) \cdot (n-k-1)!$, the smaller factorial cancels, leaving an $(n-k)$ in the numerator.
> > >
> > > The entire messy fraction collapses down to:
> > > $$\boxed{\;\dfrac{n-k}{k+1}\;}$$
> > >
> > > **Step 3 — Unpack the untagged-elk fraction** $\dfrac{\binom{N-n}{m-k-1}}{\binom{N-n}{m-k}}$.
> > >
> > > Same playbook. Expand into factorials and multiply by the reciprocal:
> > > $$\frac{(N-n)!}{(m-k-1)!\,\bigl((N-n) - (m-k-1)\bigr)!} \;\cdot\; \frac{(m-k)!\,\bigl((N-n) - (m-k)\bigr)!}{(N-n)!}$$
> > > Clean up the inner parentheses:
> > > $$\frac{(N-n)!}{(m-k-1)!\,(N-n-m+k+1)!} \;\cdot\; \frac{(m-k)!\,(N-n-m+k)!}{(N-n)!}$$
> > > Time to cancel again:
> > > 1. The $(N-n)!$ on top and bottom cancel out perfectly.
> > > 2. Look at $\dfrac{(m-k)!}{(m-k-1)!}$. The top is one step larger, so the factorials cancel, leaving $(m-k)$ in the numerator.
> > > 3. Look at $\dfrac{(N-n-m+k)!}{(N-n-m+k+1)!}$. The bottom is exactly one step larger (because of the $+1$), so they cancel, leaving $(N-n-m+k+1)$ in the denominator.
> > >
> > > This second giant fraction collapses down to:
> > > $$\boxed{\;\dfrac{m-k}{N-n-m+k+1}\;}$$
> > >
> > > **Step 4 — Combine the pieces.**
> > >
> > > Multiply the clean result from Step 2 with the clean result from Step 3:
> > > $$\frac{P_{k+1}}{P_k} \;=\; \left(\frac{n-k}{k+1}\right) \cdot \left(\frac{m-k}{N-n-m+k+1}\right)$$
> > > Squish them together and you get the exact formula of the **hypergeometric series**:
> > > $$\frac{P_{k+1}}{P_k} \;=\; \boxed{\;\dfrac{(n-k)(m-k)}{(k+1)\,(N-n-m+k+1)}\;}$$
> > > It looks terrifying at first glance, but it is literally just a graveyard of canceled-out factorials — the same factorial-cancellation move that drives Pascal's identity (Exercise 16), applied here to neighboring binomial coefficients on each side.

> [!example] Exercise 32 — Card Guessing
> **Problem.** Four cards are face down on a table. You are told that two are red and two are black, and you need to guess which two are red and which two are black. You do this by pointing to the two cards you're guessing are red (and then implicitly you're guessing that the other two are black). Assume that all configurations are equally likely, and that you do not have psychic powers. Find the probability that exactly $j$ of your guesses are correct, for $j = 0, 1, 2, 3, 4$.
>
> > [!success]- Click to reveal solution
> > **Solution.** With $k$ true reds among the 2 guessed, total correct $= 2k$. So odd $j$ has prob 0. $P(j=0) = \binom{2}{0}\binom{2}{2}/\binom{4}{2} = 1/6$; $P(j=2) = \binom{2}{1}^2/\binom{4}{2} = 4/6 = 2/3$; $P(j=4) = 1/6$.
> >
> > **Answer.** $(1/6, 0, 2/3, 0, 1/6)$ ✓

> [!example] Exercise 33 — Two Sequential Draws
> **Problem.** A jar contains $r$ red balls and $g$ green balls, where $r$ and $g$ are fixed positive integers. A ball is drawn from the jar randomly (with all possibilities equally likely), and then a second ball is drawn randomly.
> (a) Explain intuitively why the probability of the second ball being green is the same as the probability of the first ball being green.
> (b) Define notation for the sample space of the problem, and use this to compute the probabilities from (a) and show that they are the same.
> (c) Suppose that there are 16 balls in total, and that the probability that the two balls are the same color is the same as the probability that they are different colors. What are $r$ and $g$ (list all possibilities)?
>
> > [!success]- Click to reveal solution
> > **(a) Intuition — line them up.** Instead of thinking about this as "draw one, then draw another from a now-changed jar," reach into the jar and pull all $r + g$ balls out into a single random line. The "first draw" is just the ball at position 1; the "second draw" is the ball at position 2. Because the line is a uniformly random permutation, every position is symmetric — position 2 is no more or less likely to be green than position 1. So $P(G_2) = P(G_1) = g/(r+g)$.
> >
> > **(b) Formal proof — Law of Total Probability.** Define $G_i$ = "the $i$-th ball is green" and $R_i$ = "the $i$-th ball is red." Then $P(G_1) = g/(r+g)$ directly. For $G_2$, condition on what happened first:
> > $$P(G_2) \;=\; P(G_1)\,P(G_2 \mid G_1) + P(R_1)\,P(G_2 \mid R_1) \;=\; \frac{g}{r+g}\cdot\frac{g-1}{r+g-1} + \frac{r}{r+g}\cdot\frac{g}{r+g-1}.$$
> > Combine over the common denominator:
> > $$P(G_2) \;=\; \frac{g(g-1) + rg}{(r+g)(r+g-1)} \;=\; \frac{g\,(g-1+r)}{(r+g)(r+g-1)} \;=\; \frac{g\,(r+g-1)}{(r+g)(r+g-1)} \;=\; \frac{g}{r+g}.$$
> > The algebra confirms the intuition: $P(G_1) = P(G_2)$. ✓
> >
> > **(c) Solving for $r$ and $g$.** With $r + g = 16$ and $P(\text{same colour}) = P(\text{different colours})$, both sides have denominator $16 \cdot 15$, so we can equate numerators:
> > $$r(r-1) + g(g-1) \;=\; 2rg.$$
> > Expand and rearrange: $r^2 - r + g^2 - g = 2rg$, so $r^2 - 2rg + g^2 = r + g$, which is the same as $(r-g)^2 = r+g = 16$. Therefore $r - g = \pm 4$. Combined with $r + g = 16$: $r - g = +4$ gives $(r, g) = (10, 6)$; $r - g = -4$ gives $(r, g) = (6, 10)$.
> >
> > **Answer.** $P(G_1) = P(G_2) = g/(r+g)$; for part (c), $(r, g) \in \{(10, 6), (6, 10)\}$. ✓
>
> > [!tip]- Bonus — the "skeleton-key" proof for *any* draw $j$
> > Part (b) only pins down the **second** draw. The same symmetry actually fixes **every** position at once — and combinatorics proves it in a single line, with no branching probability tree. (Without replacement, $j$ can run only up to $r+g$; after that the jar is empty.)
> >
> > **Setup — the slot method.** Let $N = r + g$. Tip the whole jar out into one random line of $N$ balls; "the $j$-th draw" is simply whoever lands in **slot $j$**. There are $N!$ equally likely orderings — that is the denominator.
> >
> > **Count the winners (a green ball in slot $j$).** Build such an ordering in two independent choices:
> > - **Slot $j$:** choose which green ball sits there — $g$ ways.
> > - **The rest:** scramble the other $N-1$ balls into the other $N-1$ slots — $(N-1)!$ ways.
> >
> > So the numerator is $g \cdot (N-1)!$.
> >
> > **Divide and cancel.**
> > $$P(G_j) \;=\; \frac{g \cdot (N-1)!}{N!} \;=\; \frac{g \cdot (N-1)!}{N \cdot (N-1)!} \;=\; \frac{g}{N} \;=\; \frac{g}{r+g}.$$
> > The $(N-1)!$ tail cancels completely. The probability isn't slowly *converging* to $g/(r+g)$ — it is *exactly* that for the 1st draw, the 4th, the 80th, and the very last. As long as you haven't peeked at the earlier draws, every position in the line is mathematically identical. $\blacksquare$

> [!example] Exercise 34 — Poker
> **Problem.** A random 5-card poker hand is dealt from a standard deck of cards. Find the probability of each of the following possibilities (in terms of binomial coefficients).
> (a) A flush (all 5 cards being of the same suit; do not count a royal flush, which is a flush with an ace, king, queen, jack, and 10).
> (b) Two pair (e.g., two 3's, two 7's, and an ace).
>
> > [!success]- Click to reveal solution
> > **Solution.** Sample space $\binom{52}{5} = 2{,}598{,}960$. (a) $\dfrac{4(\binom{13}{5} - 1)}{\binom{52}{5}} = \dfrac{4 \cdot 1286}{2{,}598{,}960} \approx 0.00198$. (b) $\dfrac{\binom{13}{2}\binom{4}{2}^2 \cdot 44}{\binom{52}{5}} = \dfrac{78 \cdot 36 \cdot 44}{2{,}598{,}960} \approx 0.04754$.
> >
> > **Answer.** ≈ $0.00198$ and ≈ $0.04754$ ✓

> [!example] Exercise 35 — At Least 3 of Every Suit
> **Problem.** A random 13-card hand is dealt from a standard deck of cards. What is the probability that the hand contains at least 3 cards of every suit?
>
> > [!success]- Click to reveal solution
> > **Solution.** Only feasible distribution: 4-3-3-3. $\dfrac{4 \binom{13}{4} \binom{13}{3}^3}{\binom{52}{13}} \approx 0.105$.
> >
> > **Answer.** ≈ $0.105$ ✓

> [!example] Exercise 36 — 30 Dice
> **Problem.** A group of 30 dice are thrown. What is the probability that 5 of each of the values $1, 2, 3, 4, 5, 6$ appear?
>
> > [!success]- Click to reveal solution
> > **Solution.** $\dfrac{30!/(5!)^6}{6^{30}}$.
> >
> > **Answer.** As above ✓

> [!example] Exercise 37 — First Ace
> **Problem.** A deck of cards is shuffled well. The cards are dealt one by one, until the first time an ace appears.
> (a) Find the probability that no kings, queens, or jacks appear before the first ace.
> (b) Find the probability that exactly one king, exactly one queen, and exactly one jack appear (in any order) before the first ace.
>
> > [!success]- Click to reveal solution
> > **Solution.** By symmetry restrict to the 16 face-card+ace cards. (a) $P$(first is an ace) $= 4/16 = 1/4$. (b) $\dfrac{12}{16} \cdot \dfrac{8}{15} \cdot \dfrac{4}{14} \cdot \dfrac{4}{13} = 16/455$.
> >
> > **Answer.** (a) $1/4$ — (b) $16/455$ ✓

> [!example] Exercise 38 — Round Table
> **Problem.** Tyrion, Cersei, and ten other people are sitting at a round table, with their seating arrangement having been randomly assigned. What is the probability that Tyrion and Cersei are sitting next to each other? Find this in two ways:
> (a) using a sample space of size $12!$, where an outcome is fully detailed about the seating;
> (b) using a much smaller sample space, which focuses on Tyrion and Cersei.
>
> > [!success]- Click to reveal solution
> > **Solution.** (a) $\dfrac{12 \cdot 2 \cdot 10!}{12!} = \dfrac{2}{11}$. (b) Fix Tyrion; 2 of Cersei's 11 remaining seats are adjacent: $2/11$.
> >
> > **Answer.** $2/11$ ✓

> [!example] Exercise 39 — Couples Committee
> **Problem.** An organization with $2n$ people consists of $n$ married couples. A committee of size $k$ is selected, with all possibilities equally likely. Find the probability that there are exactly $j$ married couples within the committee.
>
> > [!success]- Click to reveal solution
> > **Solution.** $\dfrac{\binom{n}{j} \binom{n-j}{k-2j} 2^{k-2j}}{\binom{2n}{k}}$.
> >
> > **Answer.** As above ✓

> [!example] Exercise 40 — Monotone Draws
> **Problem.** There are $n$ balls in a jar, labeled with the numbers $1, 2, \ldots, n$. A total of $k$ balls are drawn, one by one with replacement, to obtain a sequence of numbers.
> (a) What is the probability that the sequence obtained is strictly increasing?
> (b) What is the probability that the sequence obtained is increasing (but not necessarily strictly increasing, i.e., there can be repetitions)?
>
> > [!success]- Click to reveal solution
> > **Solution.** (a) $\binom{n}{k}/n^k$. (b) Stars-and-bars: $\binom{n+k-1}{k}/n^k$.
> >
> > **Answer.** As above ✓

> [!example] Exercise 41 — Exactly One Empty Box
> **Problem.** Each of $n$ balls is independently placed into one of $n$ boxes, with all boxes equally likely. What is the probability that exactly one box is empty?
>
> > [!success]- Click to reveal solution
> > **Solution.** Distribution must be one box with 2 balls, $n-2$ boxes with 1, one box empty. Count: $n \cdot \binom{n}{2} \cdot (n-1)! = \binom{n}{2} \cdot n!$. $P = \dfrac{\binom{n}{2} \cdot n!}{n^n}$.
> >
> > **Answer.** $\dfrac{\binom{n}{2} n!}{n^n}$ ✓
>
> > [!example] 📂 Interactive walkthrough
> > Step the value of $n$ (2–7), watch a random winning arrangement render across the boxes (one empty, one crowded with 2 balls, the rest with 1 each), and see the four-step count construction with live values. A side-by-side comparison shows the correct probability $n!\binom{n}{2}/n^n$ next to the Stars-and-Bars-trap "answer" $n(n-1)/\binom{2n-1}{n}$ that catches almost everyone the first time:
> >
> > 👉 **[Open: Exactly One Empty Box — The Stars-and-Bars Trap](exercise_41_empty_box_interactive.html)**
> >
> > Hosted as a self-contained HTML file in this folder. Clicking opens it in your default browser.
>
> > [!warning] The Stars-and-Bars trap
> > A common attempt at this problem uses *identical* balls and divides by the Stars-and-Bars total $\binom{2n-1}{n}$. With identical balls the count of "winning" arrangements is just $n(n-1)$ (pick empty box × pick crowded box), giving $P = \dfrac{n(n-1)}{\binom{2n-1}{n}}$. **This is wrong.**
> >
> > **The 2-ball, 2-box proof.** With distinguishable Ball A and Ball B there are 4 physical realities:
> > 1. A in Box 1, B in Box 1 — Box 2 empty
> > 2. A in Box 2, B in Box 2 — Box 1 empty
> > 3. A in Box 1, B in Box 2 — no empty box
> > 4. A in Box 2, B in Box 1 — no empty box
> >
> > Two of these four equally likely outcomes have an empty box, so the true probability is $\tfrac{2}{4} = \tfrac{1}{2}$. Stars and Bars, treating balls as identical, *merges* realities 3 and 4 into a single "one ball in each box" outcome — shrinking the denominator from 4 to 3 and giving $\tfrac{2}{3}$. The wrong answer comes from pretending the "one each" outcome is as likely as either "both in one box" outcome, when in physical reality it's twice as likely.
> >
> > **The golden rule.** When computing probabilities of *physical events* (balls, dice, coins), the items must be treated as distinct. Stars and Bars is a *counting* tool for partitions — its outcomes are not uniformly distributed, so dividing by its sample-space count never gives a valid probability of a physical event.

> [!example] Exercise 42 — Norepeatword Approaches $1/e$
> **Problem.** A norepeatword is a sequence of at least one (and possibly all) of the usual 26 letters a, b, c, ..., z, with repetitions not allowed. For example, "course" is a norepeatword, but "statistics" is not. Order matters, e.g., "course" is not the same as "source". A norepeatword is chosen randomly, with all norepeatwords equally likely. Show that the probability that it uses all 26 letters is very close to $1/e$.
>
> > [!success]- Click to reveal solution
> > **Solution.** Total norepeatwords $= \sum_{k=1}^{26} \dfrac{26!}{(26-k)!}$. Favorable $= 26!$. Ratio $= \dfrac{1}{\sum_{j=0}^{25} 1/j!}$. Since $e = \sum_{j=0}^{\infty} 1/j!$ and the tail beyond $j=25$ is essentially 0, denominator $\approx e$, so $P \approx 1/e$.
> >
> > **Answer.** $\approx 1/e$ ✓

---

## Axioms of Probability (Exercises 43–48)

> [!example] Exercise 43 — Bonferroni-Style Bounds
> **Problem.** Show that for any events $A$ and $B$, $P(A) + P(B) - 1 \le P(A \cap B) \le P(A \cup B) \le P(A) + P(B)$. For each of these three inequalities, give a simple criterion for when the inequality is actually an equality (e.g., give a simple condition such that $P(A \cap B) = P(A \cup B)$ if and only if the condition holds).
>
> > [!success]- Click to reveal solution
> > **Solution.** All three from inclusion-exclusion + non-negativity + monotonicity. Equalities: (1) iff $P(A \cup B) = 1$; (2) iff $P(A) = P(B) = P(A \cap B)$; (3) iff $A, B$ disjoint. ✓
>
> > [!tip]- Intuition — why bound (1) is equality exactly when $P(A \cup B) = 1$
> > Start from the *always-true* identity (rearranged inclusion–exclusion):
> > $$P(A \cap B) = P(A) + P(B) - P(A \cup B).$$
> > The lower bound $P(A) + P(B) - 1$ simply **swaps $P(A \cup B)$ for $1$**. Since $P(A \cup B) \le 1$ always, replacing it with $1$ subtracts *at least as much* — pushing the right-hand side **down** — which is exactly why $P(A) + P(B) - 1 \le P(A \cap B)$. The two sides coincide only when the swap changed nothing, i.e. when $P(A \cup B) = 1$ exactly. Geometrically, $P(A \cup B) = 1$ means $A$ and $B$ together cover the *whole* sample space — there is **no outcome where both fail**.
> >
> > **Equality, on a die.** $A = \{1,2,3,4\}$ ("less than 5"), $B = \{3,4,5,6\}$ ("greater than 2"). Then $A \cup B = \{1,\dots,6\}$ so $P(A \cup B) = 1$, and $A \cap B = \{3,4\}$ so $P(A \cap B) = \tfrac{2}{6}$. Check: $\tfrac{4}{6} + \tfrac{4}{6} - 1 = \tfrac{2}{6}$ ✓ — a perfect equality, because the two events blanket every face.
> >
> > **Strict, on a die.** $A = \{1\}$, $B = \{2\}$. Now $A \cup B = \{1,2\}$, so $P(A \cup B) = \tfrac{2}{6} \ne 1$. The bound gives $\tfrac{1}{6} + \tfrac{1}{6} - 1 = -\tfrac{4}{6} \le 0 = P(A \cap B)$ — true, but nowhere near tight. The "$-1$" is a worst-case cushion; it stops wasting room only when $A \cup B$ covers 100% of the outcomes.

> [!example] Exercise 44 — Set Difference
> **Problem.** Let $A$ and $B$ be events. The difference $B - A$ is defined to be the set of all elements of $B$ that are not in $A$. Show that if $A \subseteq B$, then $P(B - A) = P(B) - P(A)$, directly using the axioms of probability.
>
> > [!success]- Click to reveal solution
> > **Solution.** $B = A \cup (B - A)$, disjoint. By countable additivity, $P(B) = P(A) + P(B - A)$. ✓

> [!example] Exercise 45 — Symmetric Difference
> **Problem.** Let $A$ and $B$ be events. The symmetric difference $A \Delta B$ is defined to be the set of all elements that are in $A$ or $B$ but not both. In logic and engineering, this event is also called the XOR (exclusive or) of $A$ and $B$. Show that $P(A \Delta B) = P(A) + P(B) - 2P(A \cap B)$, directly using the axioms of probability.
>
> > [!success]- Click to reveal solution
> > **Solution.** $A \Delta B = (A \cap B^c) \sqcup (B \cap A^c)$. Since $A = (A \cap B) \sqcup (A \cap B^c)$, additivity gives $P(A \cap B^c) = P(A) - P(A \cap B)$. Symmetrically for $B$. Sum the two. ✓

> [!example] Exercise 46 — Exactly $k$ vs At Least $k$
> **Problem.** Let $A_1, A_2, \ldots, A_n$ be events. Let $B_k$ be the event that exactly $k$ of the $A_i$ occur, and $C_k$ be the event that at least $k$ of the $A_i$ occur, for $0 \le k \le n$. Find a simple expression for $P(B_k)$ in terms of $P(C_k)$ and $P(C_{k+1})$.
>
> > [!success]- Click to reveal solution
> > **Solution.** $C_k = B_k \sqcup C_{k+1}$ (disjoint). So $P(B_k) = P(C_k) - P(C_{k+1})$. ✓
>
> > [!tip]- Intuition — the poker-hand way to see it
> > Strip away the $A_i$ notation and picture a 5-card poker hand, with "Hearts" standing in for "the $A_i$ that occur." Take $k = 3$:
> > - **$B_k$ — exactly $k$:** you hold *exactly* 3 Hearts.
> > - **$C_k$ — at least $k$:** you hold *at least* 3 Hearts (3, 4, or 5).
> > - **$C_{k+1}$ — at least $k+1$:** you hold *at least* 4 Hearts (4 or 5).
> >
> > **1 — The logical sentence.** "At least 3" is the same as "exactly 3 **or** at least 4":
> > $$C_k = B_k \cup C_{k+1}.$$
> >
> > **2 — The disjoint check.** Can one hand hold *exactly* 3 Hearts **and** *at least* 4 Hearts at the same time? No — impossible. The two pieces are mutually exclusive, so the union is allowed to become a sum (additivity).
> >
> > **3 — The algebra.** Wrap $P(\cdot)$ around the equation, turning $\cup$ into $+$:
> > $$P(C_k) = P(B_k) + P(C_{k+1}),$$
> > then subtract $P(C_{k+1})$ from both sides:
> > $$P(B_k) = P(C_k) - P(C_{k+1}).$$
> > In words: to get the probability of *exactly* $k$, take "at least $k$" and chop off the "too many" cases ($k+1$ and beyond).

> [!example] Exercise 47 — Independence Properties
> **Problem.** Events $A$ and $B$ are independent if $P(A \cap B) = P(A)P(B)$ (independence is explored in detail in the next chapter).
> (a) Give an example of independent events $A$ and $B$ in a finite sample space $S$ (with neither equal to $\emptyset$ or $S$), and illustrate it with a Pebble World diagram.
> (b) Consider the experiment of picking a random point in the rectangle $R = \{(x, y) : 0 < x < 1, 0 < y < 1\}$, where the probability of the point being in any particular region contained within $R$ is the area of that region. Let $A_1$ and $B_1$ be rectangles contained within $R$, with areas not equal to 0 or 1. Let $A$ be the event that the random point is in $A_1$, and $B$ be the event that the random point is in $B_1$. Give a geometric description of when it is true that $A$ and $B$ are independent. Also, give an example where they are independent and another example where they are not independent.
> (c) Show that if $A$ and $B$ are independent, then $P(A \cup B) = P(A) + P(B) - P(A)P(B) = 1 - P(A^c)P(B^c)$.
>
> > [!success]- Click to reveal solution
> > **Solution.** (a) Two coin flips, $A$ = first H, $B$ = second H. (b) Independent iff $\text{Area}(A_1 \cap B_1) = \text{Area}(A_1) \cdot \text{Area}(B_1)$. (c) Inclusion-exclusion plus substitution: $P(A) + P(B) - P(A)P(B) = 1 - (1-P(A))(1-P(B)) = 1 - P(A^c)P(B^c)$. ✓

> [!example] Exercise 48 — Dutch Book on Arby
> **Problem.** Arby has a belief system assigning a number $P_{\text{Arby}}(A)$ between 0 and 1 to every event $A$ (for some sample space). This represents Arby's degree of belief about how likely $A$ is to occur. For any event $A$, Arby is willing to pay a price of $1000 \cdot P_{\text{Arby}}(A)$ dollars to buy a certificate that pays &#36;1000 if $A$ occurs (and no value if $A$ does not occur). Likewise, Arby is willing to sell such a certificate at the same price. Indeed, Arby is willing to buy or sell any number of certificates at this price, as Arby considers it the "fair" price.
> Arby stubbornly refuses to accept the axioms of probability. In particular, suppose that there are two disjoint events $A$ and $B$ with $P_{\text{Arby}}(A \cup B) \neq P_{\text{Arby}}(A) + P_{\text{Arby}}(B)$. Show how to make Arby go bankrupt, by giving a list of transactions Arby is willing to make that will guarantee that Arby will lose money (you can assume it will be known whether $A$ occurred and whether $B$ occurred the day after any certificates are bought/sold).
>
> > [!success]- Click to reveal solution
> > **Solution.** If $P(A \cup B) < P(A) + P(B)$: buy $A \cup B$ from Arby (cheap), sell $A$ and $B$ to Arby (expensive). Upfront profit $= 1000(P(A) + P(B) - P(A \cup B)) > 0$. Future payouts cancel because $A, B$ disjoint. Reverse direction is symmetric. ✓

---

## Inclusion-Exclusion (Exercises 49–55)

> [!example] Exercise 49 — Die Values Missing
> **Problem.** A fair die is rolled $n$ times. What is the probability that at least 1 of the 6 values never appears?
>
> > [!success]- Click to reveal solution
> > **Solution.** $A_i$ = value $i$ never appears. By I-E:
> > $$6\!\left(\frac{5}{6}\right)^n - 15\!\left(\frac{4}{6}\right)^n + 20\!\left(\frac{3}{6}\right)^n - 15\!\left(\frac{2}{6}\right)^n + 6\!\left(\frac{1}{6}\right)^n$$
> >
> > **Answer.** As above ✓

> [!example] Exercise 50 — Bridge Hand Void in a Suit
> **Problem.** A card player is dealt a 13-card hand from a well-shuffled, standard deck of cards. What is the probability that the hand is void in at least one suit ("void in a suit" means having no cards of that suit)?
>
> > [!success]- Click to reveal solution
> > **Solution.** $\dfrac{4\binom{39}{13} - 6\binom{26}{13} + 4}{\binom{52}{13}}$ (the four-suit-void term is impossible).
> >
> > **Answer.** As above ✓

> [!example] Exercise 51 — All 4 Seasons in 7 Birthdays
> **Problem.** For a group of 7 people, find the probability that all 4 seasons (winter, spring, summer, fall) occur at least once each among their birthdays, assuming that all seasons are equally likely.
>
> > [!success]- Click to reveal solution
> > **Solution.** Complement: $4(3/4)^7 - 6(2/4)^7 + 4(1/4)^7 - 0 = (8748 - 768 + 4)/16384 = 7984/16384$. So $P = 8400/16384 = 525/1024 \approx 0.5127$.
> >
> > **Answer.** $525/1024$ ✓

> [!example] Exercise 52 — Same Seat, 20 Students
> **Problem.** A certain class has 20 students, and meets on Mondays and Wednesdays in a classroom with exactly 20 seats. In a certain week, everyone in the class attends both days. On both days, the students choose their seats completely randomly (with one student per seat). Find the probability that no one sits in the same seat on both days of that week.
>
> > [!success]- Click to reveal solution
> > **Solution.** Derangement: $\sum_{k=0}^{20} (-1)^k/k! \approx 1/e \approx 0.368$.
> >
> > **Answer.** $\approx 1/e$ ✓

> [!example] Exercise 53 — 8-Char Password
> **Problem.** Fred needs to choose a password for a certain website. Assume that he will choose an 8-character password, and that the legal characters are the lowercase letters a, b, c, ..., z, the uppercase letters A, B, C, ..., Z, and the numbers 0, 1, ..., 9.
> (a) How many possibilities are there if he is required to have at least one lowercase letter in his password?
> (b) How many possibilities are there if he is required to have at least one lowercase letter and at least one uppercase letter in his password?
> (c) How many possibilities are there if he is required to have at least one lowercase letter, at least one uppercase letter, and at least one number in his password?
>
> > [!success]- Click to reveal solution
> > **Solution.** Total $62^8$. (a) $62^8 - 36^8$. (b) $62^8 - 2 \cdot 36^8 + 10^8$. (c) $62^8 - 52^8 - 2 \cdot 36^8 + 2 \cdot 26^8 + 10^8$.
> >
> > **Answer.** As above ✓
> >
> > [!tip]- The "exactly $k$ lowercase" method for part (a) — and the bug to avoid
> > Part (a) also yields to the long way: add up the cases by **how many lowercase letters appear**, $k = 1, 2, \ldots, 8$. Split the 62 characters into two camps — **lowercase** (26 of them) and **everything else** (36 = 26 uppercase + 10 digits).
> >
> > **Exactly $k$ lowercase letters** — choose which $k$ of the 8 slots are lowercase, fill them from 26 letters, and fill the remaining slots from the 36 others:
> > $$\binom{8}{k}\,26^{k}\,36^{\,8-k}$$
> >
> > **Sum over $k = 1 \ldots 8$** — by the binomial theorem this collapses straight back to the complement:
> > $$\sum_{k=1}^{8}\binom{8}{k}\,26^{k}\,36^{8-k} \;=\; (26+36)^8 - 36^8 \;=\; 62^8 - 36^8 \;=\; \mathbf{215{,}518{,}995{,}677{,}440}.$$
> >
> > **The bug to avoid.** Don't multiply by a *second* binomial $\binom{8}{8-k}$ for the leftover slots. Once the $k$ lowercase positions are chosen, the remaining $8-k$ are **already locked in place** — an extra $\binom{8}{8-k}$ double-counts the arrangement. It's redundant anyway, since $\binom{8}{k} = \binom{8}{8-k}$: you only ever pick positions for **one** camp, and the other is filled by default.
> >
> > **Footnote — the base for the leftover slots is *the size of the other camp*.** It is $36^{8-k}$ here only because this problem's non-lowercase pool really is 36 characters (26 uppercase + 10 digits). In the simplified variant with **no uppercase** (legal pool = 36: lowercase + digits), the other camp is just the 10 digits, and the same method gives
> > $$\sum_{k=1}^{8}\binom{8}{k}\,26^{k}\,10^{8-k} \;=\; 36^8 - 10^8 \;=\; 2{,}821{,}009{,}907{,}456.$$
> > Same skeleton, different base — always ask *"what may the remaining slots contain?"* before picking the exponent's base.

> [!example] Exercise 54 — Class Every Day
> **Problem.** Alice attends a small college in which each class meets only once a week. She is deciding between 30 non-overlapping classes. There are 6 classes to choose from for each day of the week, Monday through Friday. Trusting in the benevolence of randomness, Alice decides to register for 7 randomly selected classes out of the 30, with all choices equally likely. What is the probability that she will have classes every day, Monday through Friday? (This problem can be done either directly using the naive definition of probability, or using inclusion-exclusion.)
>
> > [!success]- Click to reveal solution
> > **Solution.** Complement via I-E: $P(\text{some day missing}) = [5\binom{24}{7} - 10\binom{18}{7} + 10\binom{12}{7}]/\binom{30}{7}$. So $P(\text{class every day}) = 114/377 \approx 0.302$.
> >
> > **Answer.** $114/377$ ✓

> [!example] Exercise 55 — Mixed Committee
> **Problem.** A club consists of 10 seniors, 12 juniors, and 15 sophomores. An organizing committee of size 5 is chosen randomly (with all subsets of size 5 equally likely).
> (a) Find the probability that there are exactly 3 sophomores in the committee.
> (b) Find the probability that the committee has at least one representative from each of the senior, junior, and sophomore classes.
>
> > [!success]- Click to reveal solution
> > **Solution.** Total $\binom{37}{5}$. (a) $\binom{15}{3}\binom{22}{2}/\binom{37}{5}$. (b) $1 - [\binom{27}{5} + \binom{25}{5} + \binom{22}{5} - \binom{15}{5} - \binom{12}{5} - \binom{10}{5}]/\binom{37}{5}$.
> >
> > **Answer.** As above ✓

---

## Mixed Practice (Exercises 56–62)

> [!example] Exercise 56 — Comparison Fills
> **Problem.** For each part, decide whether the blank should be filled in with $=$, $<$, or $>$, and give a clear explanation. In (a) and (b), order doesn't matter.
> (a) (number of ways to choose 5 people out of 10) ____ (number of ways to choose 6 people out of 10)
> (b) (number of ways to break 10 people into 2 teams of 5) ____ (number of ways to break 10 people into a team of 6 and a team of 4)
> (c) (probability that all 3 people in a group of 3 were born on January 1) ____ (probability that in a group of 3 people, 1 was born on each of January 1, 2, and 3)
>
> Martin and Gale play an exciting game of "toss the coin", where they toss a fair coin until the pattern $HH$ occurs (two consecutive Heads) or the pattern $TH$ occurs (Tails followed immediately by Heads). Martin wins the game if and only if $HH$ occurs before $TH$ occurs.
> (d) (probability that Martin wins) ____ $1/2$
>
> > [!success]- Click to reveal solutions
> > **(a)** $\binom{10}{5} = 252$ vs $\binom{10}{6} = 210$. **Answer: $>$**
> >
> > **(b)** Two teams of 5: $\binom{10}{5}/2 = 126$. Team of 6 and team of 4: $\binom{10}{4} = 210$. **Answer: $<$**
> >
> > **(c)** $P$(all on Jan 1) $= (1/365)^3$ vs $P$(one each on three specific days) $= 6 \cdot (1/365)^3$. **Answer: $<$**
> >
> > **(d)** Penney's coin game (HH vs TH): Martin (HH) wins only if first two flips are HH $= 1/4$, so $1/4 < 1/2$. **Answer: $<$** ✓

> [!example] Exercise 57 — Caesar's Last Breath
> **Problem.** Take a deep breath before attempting this problem. In the book *Innumeracy*, John Allen Paulos writes:
> "Now for better news of a kind of immortal persistence. First, take a deep breath. Assume Shakespeare's account is accurate and Julius Caesar gasped ['Et tu, Brute!'] before breathing his last. What are the chances you just inhaled a molecule which Caesar exhaled in his dying breath?"
> Assume that one breath of air contains $10^{22}$ molecules, and that there are $10^{44}$ molecules in the atmosphere. (These are slightly simpler numbers than the estimates that Paulos gives; for the purposes of this problem, assume that these are exact. Of course, in reality there are many complications such as different types of molecules in the atmosphere, chemical reactions, variation in lung capacities, etc.)
> Suppose that the molecules in the atmosphere now are the same as those in the atmosphere when Caesar was alive, and that in the 2000 years or so since Caesar, these molecules have been scattered completely randomly through the atmosphere. Also assume that Caesar's last breath was sampled without replacement but that your breathing is sampled with replacement (without replacement makes more sense but with replacement is easier to work with, and is a good approximation since the number of molecules in the atmosphere is so much larger than the number of molecules in one breath).
> Find the probability that at least one molecule in the breath you just took was shared with Caesar's last breath, and give a simple approximation in terms of $e$.
> Hint: As discussed in the math appendix, $(1 + x/n)^n \approx e^x$ for $n$ large.
>
> > [!success]- Click to reveal solution
> > **Solution.** $1 - (1 - 10^{-22})^{10^{22}} \to 1 - e^{-1}$.
> >
> > **Answer.** $1 - e^{-1} \approx 0.632$ ✓

> [!example] Exercise 58 — Widget Inspector
> **Problem.** A widget inspector inspects 12 widgets and finds that exactly 3 are defective. Unfortunately, the widgets then get all mixed up and the inspector has to find the 3 defective widgets again by testing widgets one by one.
> (a) Find the probability that the inspector will now have to test at least 9 widgets.
> (b) Find the probability that the inspector will now have to test at least 10 widgets.
>
> > [!success]- Click to reveal solution
> > **Solution.** Treat the 3 defective positions as uniformly distributed in 12 spots. (a) Complement: all 3 in first 8 = $\binom{8}{3}/\binom{12}{3} = 56/220$. So $P = 1 - 56/220 = 41/55$. (b) $1 - \binom{9}{3}/\binom{12}{3} = 1 - 84/220 = 34/55$.
> >
> > **Answer.** (a) $41/55$ — (b) $34/55$ ✓

> [!example] Exercise 59 — Chocolate Distributions
> **Problem.** There are 15 chocolate bars and 10 children. In how many ways can the chocolate bars be distributed to the children, in each of the following scenarios?
> (a) The chocolate bars are fungible (interchangeable).
> (b) The chocolate bars are fungible, and each child must receive at least one.
> Hint: First give each child a chocolate bar, and then decide what to do with the rest.
> (c) The chocolate bars are not fungible (it matters which particular bar goes where).
> (d) The chocolate bars are not fungible, and each child must receive at least one.
> Hint: The strategy suggested in (b) does not apply. Instead, consider randomly giving the chocolate bars to the children, and apply inclusion-exclusion.
>
> > [!success]- Click to reveal solution
> > **Solution.** (a) Stars-and-bars: $\binom{24}{15}$. (b) Reserve 1 each, distribute 5: $\binom{14}{5}$. (c) Each bar 10 choices: $10^{15}$. (d) Inclusion-exclusion (surjection count): $\sum_{j=0}^{10} (-1)^j \binom{10}{j} (10-j)^{15}$.
> >
> > **Answer.** As above ✓

> [!example] Exercise 60 — Bootstrap Sampling
> **Problem.** Given $n \ge 2$ numbers $(a_1, a_2, \ldots, a_n)$ with no repetitions, a bootstrap sample is a sequence $(x_1, x_2, \ldots, x_n)$ formed from the $a_j$'s by sampling with replacement with equal probabilities. Bootstrap samples arise in a widely used statistical method known as the bootstrap. For example, if $n = 2$ and $(a_1, a_2) = (3, 1)$, then the possible bootstrap samples are $(3, 3), (3, 1), (1, 3)$, and $(1, 1)$.
> (a) How many possible bootstrap samples are there for $(a_1, \ldots, a_n)$?
> (b) How many possible bootstrap samples are there for $(a_1, \ldots, a_n)$, if order does not matter (in the sense that it only matters how many times each $a_j$ was chosen, not the order in which they were chosen)?
> (c) One random bootstrap sample is chosen (by sampling from $a_1, \ldots, a_n$ with replacement, as described above). Show that not all unordered bootstrap samples (in the sense of (b)) are equally likely. Find an unordered bootstrap sample $b_1$ that is as likely as possible, and an unordered bootstrap sample $b_2$ that is as unlikely as possible. Let $p_1$ be the probability of getting $b_1$ and $p_2$ be the probability of getting $b_2$ (so $p_i$ is the probability of getting the specific unordered bootstrap sample $b_i$). What is $p_1/p_2$? What is the ratio of the probability of getting an unordered bootstrap sample whose probability is $p_1$ to the probability of getting an unordered sample whose probability is $p_2$?
>
> > [!success]- Click to reveal solution
> > **Solution.** (a) $n^n$. (b) Stars-and-bars: $\binom{2n-1}{n}$. (c) Most likely (all distinct): $n!/n^n$. Least likely (all same): $1/n^n$. Ratio $p_1/p_2 = n!$. There's 1 "all distinct" class but $n$ "all same" classes (one per value), so class-probability ratio $= n!/n = (n-1)!$.
> >
> > **Answer.** (a) $n^n$ — (b) $\binom{2n-1}{n}$ — (c) $n!$ and $(n-1)!$ ✓
>
> > [!tip]- Walkthrough — part (c): why arrangements drive the probability
> > **The key idea.** Every *ordered* sequence is equally likely, with probability $1/n^n$. So an *unordered* sample's probability is just
> > $$P(\text{unordered sample}) = \frac{\#\{\text{ordered sequences that produce it}\}}{n^n}.$$
> > An unordered sample is likely in exact proportion to **how many ways it can be arranged** — which depends only on how many repeats it has.
> >
> > **The two extremes.**
> > - **Most likely $b_1$ — all distinct**, e.g. $(a_1, a_2, \ldots, a_n)$: with $n$ different values it has $n!$ arrangements, so $p_1 = n!/n^n$.
> > - **Least likely $b_2$ — all the same**, e.g. $(a_1, a_1, \ldots, a_1)$: only $1$ arrangement, so $p_2 = 1/n^n$.
> >
> > $$\frac{p_1}{p_2} = \frac{n!/n^n}{1/n^n} = n!.$$
> > A specific all-distinct sample is $n!$ times likelier than a specific all-same sample.
> >
> > **The tricky "an" ratio.** The final question swaps "the sample $b_i$" for "**an** unordered sample whose probability is $p_i$" — i.e. the whole *class*. Count each class's members:
> > - All-distinct samples: exactly **1** exists (the full set $\{a_1,\ldots,a_n\}$). Class probability $= 1 \cdot \dfrac{n!}{n^n}$.
> > - All-same samples: there are **$n$** of them (all $a_1$, or all $a_2$, …). Class probability $= n \cdot \dfrac{1}{n^n}$.
> >
> > $$\frac{P(\text{class like } b_1)}{P(\text{class like } b_2)} = \frac{n!/n^n}{n/n^n} = \frac{n!}{n} = (n-1)!.$$
> > The extra factor of $n$ — the number of all-same samples — divides $n!$ down to $(n-1)!$.
> >
> > **The middle of the spectrum** ($n = 3$, so $3^3 = 27$ ordered sequences). Probability slides with the number of repeats:
> >
> > | Unordered sample | arrangements | probability |
> > |---|---:|---:|
> > | all same $(a,a,a)$ | $1$ | $1/27$ |
> > | one pair $(a,a,b)$ | $3!/2! = 3$ | $3/27$ |
> > | all distinct $(a,b,c)$ | $3! = 6$ | $6/27$ |
> >
> > **Sanity check:** $3\,(\text{all-same})\cdot 1 + 6\,(\text{one-pair})\cdot 3 + 1\,(\text{all-distinct})\cdot 6 = 3 + 18 + 6 = 27 = 3^3$ ✓, and $3 + 6 + 1 = 10 = \binom{5}{3}$ unordered samples — matching parts (a) and (b).

> [!example] Exercise 61 — Lost Boarding Pass
> **Problem.** There are 100 passengers lined up to board an airplane with 100 seats (with each seat assigned to one of the passengers). The first passenger in line crazily decides to sit in a randomly chosen seat (with all seats equally likely). Each subsequent passenger takes their assigned seat if available, and otherwise sits in a random available seat. What is the probability that the last passenger in line gets to sit in their assigned seat? (This is a common interview problem, and a beautiful example of the power of symmetry.)
> Hint: Call the seat assigned to the $j$th passenger in line "seat $j$" (regardless of whether the airline calls it seat 23A or whatever). What are the possibilities for which seats are available to the last passenger in line, and what is the probability of each of these possibilities?
>
> > [!success]- Click to reveal solution
> > **Solution.** Symmetry argument: at every step, seat 1 and seat 100 are treated identically by displaced passengers (neither is anyone's "own" seat for $j = 2, \ldots, 99$). The chain ends when seat 1 OR seat 100 is taken, each equally likely.
> >
> > **Answer.** $1/2$ ✓

> [!example] Exercise 62 — Non-Uniform Birthday
> **Problem.** In the birthday problem, we assumed that all 365 days of the year are equally likely (and excluded February 29). In reality, some days are slightly more likely as birthdays than others. For example, scientists have long struggled to understand why more babies are born 9 months after a holiday. Let $p = (p_1, p_2, \ldots, p_{365})$ be the vector of birthday probabilities, with $p_j$ the probability of being born on the $j$th day of the year (February 29 is still excluded, with no offense intended to Leap Dayers).
> The $k$th elementary symmetric polynomial in the variables $x_1, \ldots, x_n$ is defined by $e_k(x_1, \ldots, x_n) = \sum_{1 \le j_1 < j_2 < \dots < j_k \le n} x_{j_1} \ldots x_{j_k}$. This just says to add up all of the $\binom{n}{k}$ terms we can get by choosing and multiplying $k$ of the variables.
> Now let $k \ge 2$ be the number of people.
> (a) Find a simple expression for the probability that there is at least one birthday match, in terms of $p$ and an elementary symmetric polynomial.
> (b) Explain intuitively why it makes sense that $P$(at least one birthday match) is minimized when $p_j = 1/365$ for all $j$, by considering simple and extreme cases.
> (c) The famous arithmetic mean-geometric mean inequality says that for $x, y \ge 0$, $(x+y)/2 \ge \sqrt{xy}$. Define $r = (r_1, \ldots, r_{365})$ by $r_1 = r_2 = (p_1 + p_2)/2$, $r_j = p_j$ for $3 \le j \le 365$. Using the AM-GM bound and the identity $e_k(x_1, \ldots, x_n) = x_1 x_2 e_{k-2}(x_3, \ldots, x_n) + (x_1 + x_2) e_{k-1}(x_3, \ldots, x_n) + e_k(x_3, \ldots, x_n)$, show that $P(\text{at least one birthday match} | p) \ge P(\text{at least one birthday match} | r)$, with strict inequality if $p \neq r$. Using this, show that the value of $p$ that minimizes the probability of at least one birthday match is given by $p_j = 1/365$ for all $j$.
>
> **Typeset walkthrough of (c):** [Uneven Birthdays](<Uneven Birthdays.html>), worked alongside a 4-day year ([web version](https://dwan2333.github.io/Obsedian-knowledge-core/Mathematics/Introduction-to-Probability/Chapter-1-Probability-and-Counting/Uneven-Birthdays.html))
>
> > [!success]- Click to reveal solution
> > **Solution.** (a) $P(\text{no match}) = k! \cdot e_k(p)$, so $P(\text{match}) = 1 - k! \cdot e_k(p)$. (b) Clumped distributions force collisions (extreme: $p_1 = 1$ gives $P = 1$). (c) Using $e_k(x_1, x_2, \ldots) = x_1 x_2 E_{k-2} + (x_1 + x_2)E_{k-1} + E_k$, only the $x_1 x_2$ term varies under averaging; $((p_1 + p_2)/2)^2 \geq p_1 p_2$ by AM-GM. Iterated smoothing converges to uniform.
> >
> > **Answer.** $P(\text{match}) = 1 - k! \cdot e_k(p)$, minimized at $p_j = 1/365$ ✓
>
> > [!tip]- Walkthrough — why uniform birthdays minimize matches (parts a–c)
> > **(a) Why $P(\text{no match}) = k!\,e_k(p)$.** $e_k(p)$ adds up, over *every* set of $k$ distinct days, the product of those days' probabilities — the chance that "exactly these $k$ days are used, one per person." But $e_k$ only picks the *set* of days; it never says **which person** got **which** day. The $k$ people are distinguishable, so each chosen set can be handed out in $k!$ orders. Hence
> > $$P(\text{all distinct}) = k!\,e_k(p), \qquad P(\text{match}) = 1 - k!\,e_k(p).$$
> >
> > **(b) Why clumping hurts.** At the extreme $p_1 = 1$ — everyone born the same day — any two people match for sure, so $P(\text{match}) = 1$. Piling probability onto a few days funnels people into a narrow set of dates and forces collisions; the only escape is to spread the mass as evenly as possible, which is exactly $p_j = 1/365$.
> >
> > **(c) The smoothing step.** Replace days 1–2 by their average, $r_1 = r_2 = \frac{p_1 + p_2}{2}$, leaving every other day fixed. The hint's identity sorts the whole $e_k$ sum into three buckets, by how days $1$ and $2$ take part:
> >
> > | Bucket | Term | Hinges on | Under averaging |
> > |---|---|---|---|
> > | uses **neither** day 1 nor 2 | $e_k(x_3, \ldots)$ | the other days only | unchanged |
> > | uses **exactly one** | $(x_1 + x_2)\,e_{k-1}(x_3, \ldots)$ | the **sum** $x_1 + x_2$ | unchanged — sum preserved |
> > | uses **both** | $x_1 x_2\,e_{k-2}(x_3, \ldots)$ | the **product** $x_1 x_2$ | **changes** |
> >
> > Averaging holds the sum $x_1 + x_2$ fixed, so the first two buckets tie. Only the product bucket can move, and AM-GM forces its direction — $\left(\frac{p_1 + p_2}{2}\right)^2 \ge p_1 p_2$, strict unless $p_1 = p_2$ (the inequality itself is proved in the lemma below). Therefore $e_k(r) \ge e_k(p)$, which means ==averaging two unequal days can only **raise** $P(\text{no match})$, hence only **lower** $P(\text{match})$.==
> >
> > **Concrete check.** Suppose days 1–2 together hold $30\%$ of all birthdays. Clumpy $p = (0.20,\, 0.10)$ vs. averaged $r = (0.15,\, 0.15)$: the sum is $0.30$ for both (buckets 1–2 tie), but the product bucket splits,
> > $$0.20 \times 0.10 = 0.0200 \;<\; 0.15 \times 0.15 = 0.0225,$$
> > so $r$ carries the larger $e_k$ — fewer matches, exactly as claimed.
> >
> > **One pair → the whole year.** Each averaging move weakly raises $e_k$, and *strictly* raises it whenever the two days differ. So if **any** two days are unequal, you can smooth that pair and strictly cut the match probability — no non-uniform $p$ can be the minimizer. The one distribution with no unequal pair left to smooth is the uniform one, $p_j = 1/365$, which is therefore the unique minimizer of $P(\text{at least one match})$. $\blacksquare$
>
> > [!tip]- The AM–GM lemma behind part (c) — intuition + proof
> > Part (c) leans on the two-variable **AM–GM inequality**: for $x, y \ge 0$,
> > $$\frac{x+y}{2} \ge \sqrt{xy}, \qquad \text{with equality} \iff x = y.$$
> > *(Source: [The Famous AM-GM Inequality — Dr. Amitesh Datta](https://www.youtube.com/watch?v=xrZJ_E22wfc), 6:48.)*
> >
> > **Geometric intuition** *(at [[1:03]](https://www.youtube.com/watch?v=xrZJ_E22wfc&t=63s))*. Multiply through by $4$ to read both sides as perimeters: $\,4\sqrt{xy} \le 2x + 2y$.
> > - A **rectangle** with sides $x, y$ has area $xy$ and perimeter $2x + 2y$.
> > - The **square of equal area** $xy$ has side $\sqrt{xy}$ and perimeter $4\sqrt{xy}$.
> >
> > So AM–GM says *among all rectangles of a fixed area, the square has the smallest perimeter* — equal only when the rectangle already is a square ($x = y$). *(at [[2:05]](https://www.youtube.com/watch?v=xrZJ_E22wfc&t=125s))*
> >
> > **Algebraic proof** *(at [[2:55]](https://www.youtube.com/watch?v=xrZJ_E22wfc&t=175s))*. A real square is non-negative; add $4xy$ and factor:
> > $$(x-y)^2 \ge 0 \;\implies\; x^2 - 2xy + y^2 \ge 0 \;\implies\; x^2 + 2xy + y^2 \ge 4xy \;\implies\; (x+y)^2 \ge 4xy.$$
> > Since $x, y \ge 0$, take square roots and divide by 2: $\,x + y \ge 2\sqrt{xy}$, so $\frac{x+y}{2} \ge \sqrt{xy}$. Equality traces back to $(x-y)^2 = 0$, i.e. $x = y$. $\blacksquare$
> >
> > **Why this finishes (c).** Smooth the first two probabilities toward their mean — $r_1 = r_2 = \frac{p_1+p_2}{2}$, $r_j = p_j$ otherwise. In the identity $e_k = x_1 x_2\,E_{k-2} + (x_1+x_2)\,E_{k-1} + E_k$ (with $E_m = e_m(p_3,\ldots,p_{365})$), averaging leaves $x_1 + x_2$ and every $E_m$ **unchanged** — only the product $x_1 x_2$ moves, and AM–GM squared gives $\left(\frac{p_1+p_2}{2}\right)^2 \ge p_1 p_2$. Hence $e_k(r) \ge e_k(p)$, so $P(\text{match}\mid r) = 1 - k!\,e_k(r) \le P(\text{match}\mid p)$ (strict if $p_1 \ne p_2$). Repeatedly averaging the most-unequal pair drives $p$ to **uniform** $p_j = 1/365$ — the minimizer.

---

## Related Documents

- **[Chapter 1 (Main)](<Chapter 1 (Main).md>)** — Hub note covering sections 1.1-1.6 with definitions, examples, and figures.
- **[Introduction to Probability (Main)](<Introduction to Probability (Main).md>)** — Book-level hub.
