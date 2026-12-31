# A letter in French, partly in cipher, to Queen Mary of Hungary (Nördlingen, October 1546)

[Versión en español](README.es.md)

Biblioteca Nacional de España, **MSS/7909/178** ([viewer](https://bnedigital.bne.es/bd/es/viewer?id=c421e085-d0ee-4a83-ab62-96106037c8d3&page=4), images 4 and 5). Date noted on the leaf: 30 October 1546.

**In short.** Someone in the train of Charles V writes to his sister Mary, dowager queen of Hungary and governor of the Low Countries, during the war against Saxony and Hesse. The letter is in plain French with **two passages in cipher**. A hand of the time noted in the margin what they say. Here the key is taken from the first passage and tested on the second, and the note in the margin turns out **not to say exactly what the cipher says**.

## Reading

**First passage** (image 4). The emperor often has the couriers held back…

> «**pour non les faire partir sans quelque advantageux advertissement**»

…so as not to let them leave without some favourable news.

**Second passage** (image 5). I do not want to go on at length, so as not to weary Your Majesty with repetitions…

> «**bien pourra elle entendre l'anxieté en laquelle les bons serviteurs souvent icy se retreuvent**»

…she will well be able to understand the anxiety in which the good servants often find themselves here.

## What the margin does not say

| Place | The cipher | The margin |
|:---:|:---:|:---:|
| first passage | pour **non** les faire | "non" almost rubbed out |
| second passage | **entendre** | congnoistre |
| second passage | **les** bons serviteurs | bons serviteurs |
| second passage | souvent **icy** se retreuvent | souvent se retrouvent |

## The key

One letter per sign; several letters have two signs. The names in backticks are those used in [`transcripcion/`](transcripcion/).

| Value | Sign | Shape |
|:---:|:---:|:---:|
| a | `T'`, `:` | inverted T; two dots, upright |
| b | `T` | T |
| c | `+9` ² | cross with a hook on top |
| d | `|-` | T on its side |
| e | `..`, `^` | two dots, level; angle |
| f | `Y` | Y |
| g | `g` ¹ | arrow with a loop |
| i | `//` | two slanting strokes |
| l | `o-` | circle with a bar |
| m | `op` ¹ | circle and p joined |
| n | `8` | 8 |
| o | `=`, `8-` | two bars; 8 with a bar at top right |
| p | `-8` | 8 with a bar at the left |
| q | `8,` | 8 with a stem below |
| r | `8^`, `p` ¹ | 8 with a stem above; p |
| s | `+`, `r1` ¹ | cross; corner |
| t | `#`, `II` ¹ | two strokes with a bar; double inverted T |
| u, v | `+2` | cross with two bars |
| x | `x` | x |
| y | `8~` ² | long stem with loops |
| — | `8"` ¹, `o:` ¹ | 8 and circle with two marks above: nulls (inferred) |

¹ Occurs only once. ² Once only and without support from the margin: a guess from the sense ("icy").

## What is checked and what is not

- **Checked:** the table was closed on the first passage, and committed, before the second was copied. On the second, letters for **81 %** of the signs match the margin in order (80 % was required). The best of a thousand shuffled tables gives 45 %. Much of what is missing is the differences above.
- **Checked:** 21 of 23 words are read. In "pourra" the first sign is the one for q; "icy" is a guess.
- **Checked:** the letter is addressed *to* the queen ("Madame", "Vostre Majesté"); the library's title speaks of letters *from* the queen.
- **Inferred:** it is a draft: it has deletions and additions, and we have seen no signature.
- **NOT VERIFIED:** who wrote it. The writer says that the emperor ordered him to go with the vice-chancellor and wait for Granvelle. It could be Viglius van Zwichem, who followed that campaign; we have not checked it.
- **NOT VERIFIED:** whether it resembles the cipher of Mary of Hungary that F. J. Reales Pérez described (*Estudios Románicos* 34, 2025, [doi 10.6018/ER.614131](https://doi.org/10.6018/ER.614131)) from two letters of June 1546. We could read only the abstract.
- One copy only, made by an AI model (Claude) with the margin in view. No expert has reviewed it.

## Earlier work

The letter was in Cyphersolver's list (entry 1266), closed on 4 November 2026 because it carries a decipherment in the margin; that check describes only the first passage. We have not found any published key or full reading.

The images belong to the BNE (public domain, CC BY 4.0) and are not reproduced here. To check: `python3 -I analisis/prueba1_segundo_pasaje.py .` and `python3 -I analisis/lectura.py .`
