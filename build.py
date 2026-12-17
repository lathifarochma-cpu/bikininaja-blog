#!/usr/bin/env python3
"""
Mesin blog BikininAja (blog.bikininaja.com).
Membaca artikel/*.md (dengan front matter), menghasilkan situs statis di _site/.

Pakai:
  python build.py              -> hanya artikel status "terbit" yang tanggalnya sudah lewat (mode produksi)
  python build.py --preview    -> sertakan draf dan tanggal mendatang (hanya untuk dilihat sendiri)

Artikel yang tidak lolos cek mutu (error) TIDAK diterbitkan dan dilaporkan di log.
"""
import base64
import re, sys, shutil, html, json, math
from datetime import datetime, timezone, timedelta
from pathlib import Path
import markdown
LOGO_HEADER_B64 = "iVBORw0KGgoAAAANSUhEUgAAAjcAAABwCAYAAADi6lFTAAArzElEQVR42u2deZgcVdX/P7e6e9aEbB0ghK1ZQmiWRELgZWkWWSKyCEoAUXkRBJRd1GYRTYICOii+bLII8nsFXpGAgAqSgAo2ewhCIJ2whGbJwtJJyDaT6e669/dH1cAwJJnpqur9fJ+nn85Muu/UXaruud/zPeeAoCEQjSVUJf9ez88DfR/IdXttsxrnw8t4eG2jmvpfyvmv1NoPcr6LaaMe+ruu9W064ut870Hfn6sB67vmDV3r+vpVTBvV3t/eP9dyfwUCgUAgEAgEAoFAIBAIBAKBQCAQCAQCAaK5qaDPvb/PBanbqIX58KM56a+Nau6/n7mrJ41Vvc13kP2tRQ1GKTQ3jaYxqub+CgQCgUAgEAgEAoRJk3GQfkp/G+zkXg/9LKYPwsgIBAKBQCAQCAS1qrkpt26jETQYjZ7nppbzGjVanhs8aG4kz43kuVkXivjSFIvJacX06TbAqAlT2sJmxQStmYTWE7GsrTBmDJg6p5qUQanX0fodLGuWZTGjoIbMXjJ7WicAkyeHmB43ME2LSSUQCAQCQQV26gF9avLkUI9Rs8W483fSSp2E0cei2MaymjBGg9EYYzfGoKkQKAulLLTOgeEtlHWvZcwf3nv5f+b2HTOBQCAQCARVY9z0sDDKbL7ruTsby7oAwzetcHPE2DnHmDHYKKOctlSDCISMAQxGGRQhpUKoUBO60J1HcafS+uqFc659tff4yVITCAQCgaA8sNb/X5NDzqaszOhx5001Vmi2ZUW+DTqi850FYwrGNY8cGqNhDBuHu3GoG0KOqVMwOt9ZAB2xrMi3jRWaPXrceVN7xs8ZSwESiRJozhLJc1N7GqMg57tR+lsPeW4Gog8aaN4X6a8f5sZ1qWw29lsjVMuIu6xQ0yRdWAvGFByfDBLCtZ75whgbpcJWuAVt52aYtUu/sXj+HUvFTSUQCAQCARVibtxNePPx35totY58xrIik3S+qwAYlAqLYdOPseiMkdH5roJlRSZZrSOf2Xz89yYyfbrNZGFwBAIBwqZKnhvJc1Pi/n628SlTLKZN01vsfNbuOtI0U2ENM3au4G7YguKlOQUVagob9HIrnzv0vVdveKFnjGVwBAKBQCCg5MyNYtpUs9nYs0bocOQepcSwCUCaEzZ2rqCUNUyHI/dsNvasEUybaoT9EojmRjQ3SG0pqS0ltaVK1l/1WQHxdD163LkzVaj5YFNYK4ZNkAxOuCVs7O7HFr187aEw2QLR31ThA3kQ8FUgATS5v84BKeC+bCa1Rkbpc2N2IHAUMALoMdznAn/JZlLzZIQGNIa7A0cDW/T69XvAA9lM6gUZIUE/hkU7sJf7iri/Xg48opLpeY0dCt6js9n17Ckq0jZV57vEsCmBgWNFWsMm3zl14Zzrp4nAuKo2l/8CfgLsD7Sv52NrgCeAn2UzqWfFCOQy4ERgJOuOuiwA84BrspnUbbLK1jmOFwLfBbZczxhq4F3gpmwm9UsZMUEfo2Y3oAPYr5dR0xcfAD8HfquSad1Yxo2jATGb7XLeGGVZr4DdEw0VTDjWACPEjTGfBFkH86cNprqyyzi5cQjZRutdFr9yzetMmaJEf1PxDeaHwMXA8AF+5QNgWjaTurFBx2s/4AYgvuFUEp8gB9wBnJ/NpFbLioNoLLEj8Ft3UxrIGBaAR4HTspnUIhlBgemIX+QeyNoG8HENPA0cp5LpJTSM5ubxxy3AYOlLrHA44qQb9m9dWJaFUpDPF8jlC+TX8+r5P6UUlmVRsPUGP9/fy/mujdYGy1KEQxYhy6oGkYvCGG2FwxEsfQlg3LEXVG6T+S5wSRGGDcAmwOXudxstN8+OwLXAzgPclMFx7/03cH2p9DI1pjEaDFxThGEDEAYmAbe7rFlDacokz83nfj8NhzltY+Da2n2Bv5qO+NYNledm1IQLxlq2fhmjw0GwNpalWL2mm6ZIiJHRjfptTBvDh9mV2AXNyOhgmpoiGGM8X4StDWs617Jq9Vq6cwXCoRDtbU1EwiFsrSvJ6DjsjbIKOmSNWzL76vliYlRUK/L/cFwCXpABTshmUs830JjNAA4uYlPujU4cl94vGnzd3eoae17c/gUcF9U5cgc3LGNzEHAfMMTD1zVwh0qmT26EsQoDWLnCqVZTa5POd/rW2oQsxao13ey7xxh+csFXGLPtpljWhu0l27ZJv76Yc358B8cePpFzvnMI+YImHPJGbBQKNh+v7GTx+8v5z6vv8sTT83juxQUsXb6awYNaiURC2LauFHtjW+HmJnJdpwI/ktu1YpgMjPbx/S2Bk4Hn+zGgNu9l2Kpe7/T5fV8symZS/6yiTflEYHePhg3uKfO4aCxxQzaTWtXA2q6DPBo2Pc/rI6KxxF2NrvtqUMPGApIeDZseBudI0xE/QCXTj9e9cTNqwult5M1kY+dAKV9uEmUpurrzbBfbhD/efCbtbc0D/u7eE7fn7pvOZPactxnU3uK7Y8OGthPbciT77DGGs085mDfeep87pj/FHfc+zbLlqxk6pA1ta0z5w8MtZ6zN5FETTp+yZPYtnXLbVkQQmwD8JFUMAXv085lLXKbDCx4D/llFw/ZFYKjPNrbEca/c26BL78vAZj7b2Nhdu2LcNB7G4riE/WAocChQ98aNZbqbJ6JCmxtjGx+nMudprxRrOnMcfdhutLc1k8vbGOOIhTf8Aq0122+zKYcdNG4An+//pbXB1hrb1mhj2H6bTbnswq/x6D1Jjjz0Cyz7eA0oNWDBc6BjbmyDCm1uupsnyv1aEeyFE7rsF5u67IzHwrQ1VVMr5vf5AAwGdg1Kc1ODeX225NMUA/hgwHZAaks1Yp6buA/Wpjd7s1ND5LkZveu5P7fCTT/WhZzdUwjSMw0Usvho2So6fnICZ377IGxtinItGVO68ptaG7T59HquuWUG0379AK0tTViW+iRaq0zKG9sKN4V0IXf5ojnXXiq2RtkfvN/CifgZ7LOpRcC3spnUv9bzdx71w9xkM6lDqmjM5roPVz/IAb/IZlJTGnTd+VkPvXFrNpM6Te5kGs0tdSLwuyKExOvD0yqZ3qfexytsjNndGAPKqKAOmtoYlxExRdfaLlX6XstSWCi0NhgM550+iVGbDOXMC/+XlpYISpXRwFFGuQzT7lX+MH4QOLACf/pjnCRUK4H5OBT8jGwmtTCg9tcC+bLlkaoPrJXtxTfEBV19BsMU4Fy/Wx5wqUqmb66RbtuNIShWZjuMDvRBrKje3aBH3Jwv2Bz3lT1ZtXot3//pXQwb0o5dPvZGYTQos12Vr4/2ANgNPLoverK17gt8ByhEY4ksTiK9G7OZ1BM+2s+4htNw/G9WC/uJjqsXLAR289lGHviwgffSd92NxQ9DXnCNf4F/w6YNODyA5wDAsaYjfotKpkt5z7/pHjL8MjdzGmF+LaVC2xpjUzqHUHUiEg5RKNic+o39+e/jEyxbscZzdJYXVbExNkqFtpVHTFGRIpsCxwOPRWOJOdFY4lQvDbkp7ecGcE3pbCb1RoMwN88CXT7b+AiYRY3n+8G7BuUZYIXPplawgQi9etbclKC20p7AmIDaGo8TTeg5Z8v6Ptvr968CCwI4kD1drjw3xfQ3aE2VVV+Hy+IQCllobbjswq+yzZYj6erOY5XVxmvcsQ/A0NkFuCkaSzzqhtgWiwdwXF9esQz4YwNN8L3AGz4Zh4f65gXKZlINcRNkMymTzaT+D3gRf+6Pp7KZ1PRa6O+6fi5mvns+25cNCZAdORb/At0eDAeO6XuNxVzr+j7bq61O95njx6X+qvvsC/a4HkB/vbQx0KrgNF7RboU2hmFD2jn/9El0dna7bitBDRk5BwN/jsYSpxT58L0V+Ku76XrZqP+WzaT+1CiaG5eh+q0Pg3Cu+/1Gx6/ZsCtzQ1gM3ChDGAjTMAKnlhyBZfuHg11XVylxM04hXy/4EPiBayRR/+UXGhwhN1Jq8lF7sv02m9K1Nl+J8HCBP4wCfh2NJZJFfu8s9xRTjIFTcE9PZzUaNZfNpG4GrqQ4zYcGXgLOyGZS6UZfqNlM6hHgIpxIO4rU65zlfl/gH/sCWwXc5hj6z33llyHpBI4D/uXeWxTBNJ+jkuknaZjaUg0OpZwIqkHtzRx+yHjWdHYTEvamFjEUuKiYmk/ZTGp1NpOajFM1N8vAimZems2kThpgEUhVh5vzVTiZmecM4OHaBfwJOCKbST1HiXL11FJtKXcM78JxiaQGYFj3FM08HodppFFrSwWsufkWEHSdriE4mc9LWmtJJdNLcZJhXgWsof/IqBeAg1UyfQ81WEvL894+ety5gZ0ue/Lc/PLS4zn71EMo2LqMIl3vsG2NZVn8+9n5HHPyNQxqb0br8hy6F718rariB9RjOOniawkZ4MRi09NHY4l24HQcv/n2OJFiuA+PN4D7gVuymdSaMuU1qao8N+vp39HuJjEeGMmnEVHvAU8B12UzKamftuEx3B84FUeMOgonksoGlrib0m0+IwMFn99Ut8bJ/h0rQfNzgf1UMr2sTH1pB87AyX69A59GUr0HPAncpZLpZ2hQzULDw7IUSsFOY0azcXQjVqzsJBwOlTexnyAobAWcD5xQJCOxBviN+0Ly3AxozB6gBOJEGstN9QROegNB+XAon9Z8owSZvCfRf7BBUG6qNcDV7ksgbqnPu6YAhg8bxGabDCWXtxHZTU2v6UOiscTx1XBIlOkQCKoOxwKRErXdBnxVhliMm6qBNgbLUkRHDMa2bREVU/P6m2pw6cgiEgCNk8+nv/4Gobnx6cYZh1vfrISY4Lq+AslzQ224+kqR10eMm2Bmxzlkt7REEG9UXRjte7o6GmFuBFRb3pdG7W8QeW584nA+1YeVCpv3HK6CyHNTCyhFXh9EcxPsITufc11Ssi35xVPATe7A9i0Z1vvn3XASYA3DEaaOCmhdboYjspsuzI2gFxuwI44mYldgO2CjPuvyLZyw68eymdRDMmLrHMPRwJeA/wK2Xoex8C6OoDWFkw9qNdVTbuHoMhzqI8BxpiN+m0qmNfUv0LaAfYDDgAk4useRfbIiZ4A08DDwD1crhAiKyyQqNgaWLl9FyLIwYt34xdpsJnXnAD53R58H5yTgcuALPh9CLfQTDVGGaCZTgY3nHJxcNO0BFAP8J3B0T4RYNJaYhpOjpYmAK6gH1P5J2Uzqn+sxaH7gzvXofp57493386OxRBdORtc7s5nUtVVQkX4VTq6bO0rY/pnrum9dg+Zc4CjXKNzQGI5z38/EqQn3GnAfcFWFDZ09gHKVvNkF2JkS1HEyHfGngL09fv0SlUxfGZAb6kjg+66R28KGszdvDiRwIrvypiM+H/gVcOe6DEDTEb8YuMLj5b0OHChuKfgkKmrlqk6WfLiCSCQkrikqRmfPAA5wN1Y/p54mYOMK13hVZTZsDgOSARg2AK8A5/YJfffbH1XO8YrGEntGY4mZOEkET3VPlMUc6FqBicBvorHE4mgscWEDaG765qfZPBpL/BF4zV1bY4scwzCwE/BT4J1oLHFdNJYYXKE8N4cFVCRzIBgJHFVNGpQg7jHTEbdMR/xrOEU873ef1S0Uz2ztAvwv8JbpiB9Vgjw3SoybXsbNawve5/0PVxCJhCUMvIJ6E/d0d457A+GDlRxSQmbFVJPmxtUX/SCgENeFwEXZTGpewP0x5RqvaCxxNfAIjvahCf8arlHAFdFYYnY0ltivjjU3ptcYfh+YjZNWoT2g+ktnAv+JxhLfKGdtKdMRH46jt6GMur+jXAO5KjQofu8x0xHfAsfVeA+wTUDuva2AP5uO+EPAiAD7a8S4+VRLzBNPz6OrKycZiqvghOAmf0v5ZG8qzayUcyHdQDC1cpYDP19Pmn9V7eMRjSVGR2OJh1zjeGgJNqzdgHuKrWVWS/dtNJYYFI0lbgN+Qf/sp5cx3Ba4MRpLTCljv/YrQbmF/rAtJS7HUK570HTEv4nDgO5dAs1SCEcf+aTpiI8Pqp9i3Lh6m3ze5q8z/0NLSwQtrE21RAq9BqzFu2bErjCzYsrE2pzhnhL9aui6gN+6NaRK0Z9Sj8cQ4P9wxK6l1BNuAvzKHfd6jDS8HTgJ/4zXhjAYuDAaS1xepn59DW/lFjqBx/DOVB1b689l0xH/KXBbGVx6OwAPmo74HsLcEEzpBaUUj/xzDi/PfY/21vKVXkCYm/7w/gAMFDZQk+eDemduXJ3Nj3GizfygANyTzaQuLWF/Sqm5UcAPcQoiluO5Ngy4sphaZjWC43EiisoRbNIKfD8aS/y8lPlf3Jwz+3j8+iKcqM8VHr9/gOmIR6soz40qcuymAZeW2NDtjS2BP+C6qIS58am1yeUK/OrGhx0hsURJVRNr4aeNHPB2PTM30VhiEHABTgQQPiOj/kX/lc6rWXOzMbBnmXN3DQPOjsYSY+vknm3D0SiVM4q2FTjZNdJLlf/lQJzUEF7wHE748ps+NCX7VFGeG1OEYfMt9/kSKfM63B6n8rkwN56PqrYmFLL4zc2PMHvO2wxqE9amyliLHYBmvGtH3qhz5uYaN1rBCiAy6rwBFAWtZs1NGMd3X27sCEyrk3s2VKH0IKOBH7vGeinwFY/PkU7gYZVMd+FEb3rBINxK4bX0XDYd8QROqPYgKuMa3UKYG6+GTcEmEg4x84lXueq3DzNsSBsFWyOoKtZiPN7p0NeymdST9crcuHqPYwLYjBYCF68jMqoWNTdUsJbZaXLL+8JE4EclyAkzDicPCx5dUj1FTR/Gu2tq755yDLXwXHYrjV9B8GLysvbTakRXVKFgEw6HeG72Ak674DYi4RBKkslWFWvhahn28SGM/Ue9RktFY4kDgUvwr7PpiYz6e5n6o+o0o/Mw/NPojY4m4JhoLLF9wFqUQ/Cu33heJdOLe/6NkxwOj9nSv1hDmpvzcVy8Nb3/WI0U7t0jHg6HQzz02Escd9r1rO3OE4mEJEKqiliLaCxxIvATH5v3POC6KmASTIny2VyC/3w2/UVG1ZrmptLYLRpLfF0q0fvCdjhRTYFoUdyyAF/BG7vZCTzU6xp6oqa80PvNOLmCql5zYzriY4DTKL/ORpibYowZYwy2rV2jBkIhizVrupn6q/s56exbyOULNDdFRGdTJaxFNJb4ulsS4VYfAsCPgVsHoB+pVabgF/jX2QwkMopazHNTQQzBSS8vlejxJS7el2Bz28Tx7pL6d5/fzXSfL16wq+siq/b18W38612qYv8JV3NSPc+9Us4LFKGQM5erVq/lwUde5PrfP8rc+QsZOsRJuKm16GxKhH2iscTKIh9s4QDCmR/MZlI31uMp19XZfMPnOGngcfqPjKoHzU0BmIuTqfjebCb1Qq86SZPcU/1+BJPsL0TtU/nrWy8LXNbinmwm9XivSL3D3dckIBpQpFo8Gkvs3jNXPjHJx9w+p5LpReuInFqAt3wvI3Bqm71crcye6YiPwKkXFSTp8bE7bi8CeT6t+7cnTv3AjUrVz6o0blQAZ4+13Xk+WrqKea8v4vGn5zPz8Vd4fcH7NDdHGDFskIiHS48Wiq854ncjewA4ux4zFEdjiT2BC/Gvs1lXzSjqTHOjcUJ3f5TNpP7C57NfLwJ+D/zeNXSuwnGH+M3lMToaSxyRzaT+Vif38BLgZ+s6LLglUv4E/Mk1dK4ATsZbwU761GT6L+AFn0Li4cARHjfqThwBcV+3UZfpiP8Dp/K15SGa7xjTEf9NhSuFq36iyrYL6O+8A0wB7lhff01HvAknWeSlBJ89unqYG1trQpbFrXc+zl33phiyURu2FwNEKeyCzccrO8kuXcWyj9eQL9i0tTYzfGg72hgxbIrbJGoBObe6+HlFbto1oblxN4+fBfAAWF/NqHrS3GjgSeAMt4QH/ZT5WAScGI0lfoqTBNDP5jwYJzT8b3WguUnjVAh/YoC14M6NxhL/wX/JhlacFBB+kQC2xn+UVF88Apzukb3ZEYcpfLxK18dReE+98clWDtwLfEcl06v70RjlgFtNR/x+4Bac5JFW3TE3Pa6o+W8v5/En3qZlhDd2xbjMTyhkEQmHCDdtRLgZckaj85qIZQgp54/ZRiKk6D/MtWZPl3WkT5iKf53NhmpG1ZPmZh7w3YEYNn026MuiscQQnJpUXsWUzTgZVqlxzc0i4IcDMWz6jOHtvVicQT7ce0FoPr7s4xp6R0n1xSy8u6aGu9f1eLWtD9MR3xbHTeQHeZwadz8ohp1SyfRS0xGfjMOmfjOgfFXVw9z0jPjEUZ2c8IWlDB6Sw/aqhzGfzUCcty2Wdkd4v7OZ9ztbWJGLEFKGQZECIWXQRkleYmqOUfoApwbOFR5dLDWhuXF1Nqf4jF7wEhlVi5qbTuBOH8zUFPfEP9HHxjyyxu+tAnB/EekB+ho410VjiYPx7hLC7xiajvhonKzEXrDaZR7WtxF3mo74A3hzTQEcZjriV6pkenmVMTe74b/kwb3FGja9xlWbjvgpwKY4Wqn6YW562JTjt3+X4yc9C63DQdsBTacCrViTi/D26lae+3Aoj7y3MU+/P5xl3U0MacoTUkaYnNp5+L4I3A38zodhU/Wam2gssSOOhmhYBSKjalFz8xpwPd4r0a+OxhJ/BnbGcY/gUThay1gI3OWzjT/hRD15LbToV+B9KN4ZtHeAVD+fmQl83xVRF4utgf1x9IGfy3NThnDw9d1jOwHt+NPYTCuyvMNn+usaOD8CdsF7tGz15rkxBQu7O4LOBfOycxF0Pgzaoj1SYKfoCk7ZOcM9k2Yx88hnOGOnDApYkYsQtoS/qQHNTRjYA7gaWByNJe70UdunmjU3CrgW76GsxdSMqgfNjQZedPUffvAssMxn1FQt57lZkM2knvXZxoM47mLPa99nKYbD8a4deVol00v7+cxsYD7eyzF8uQrz3Iz3ee/9USXTrxXTh3V9ViXTr7jGta67PDdKOSyOFdCrpy3HTaXQ+TB2dxM6HyY+bCW/SrzC3494hoM2/4ila5tQdZ6Mg/rS3AzGCY1+JhpL/KzONDfb4ogPrTLUjKqH8eoC/uO3ETfU+R0fTWxSw5qbQkBjuMZde37u64keXVJxYC+8u6QeHuCm/IiPDfgA13VWFevDTXa4qY82lwF/DvAap/s8YDRebSkFnzF4dCGM3dXEziNWct+Xnmfq7vPpLITQBiyxcGopWmoocFE0lvibm8G3HjQ3W+MvNLmYmlH1MF5rcXRYQSDboPd7DvgwoLaW4kTOlBtfxnu01jt8PnHf+jDDxwa8JcHoSoK6h0fhz/X9Dk4+qaAw1+cBQ6qCW8oQsgw6H0bnw/xg99e47cCXsI1FQatA8u0Ic0M53VWHAfcVQWnX6wwXWzOqHqKl1gZw2uvBRw16v9vA+1Vg3Cgf5Ra+5CPJ5VMqmR7oGnoRR+OFx6i6r1QRszcEf9W/57nlKYK5QKetecLcBGTkKGUodLVw9PbvcesBL5HTCmMa3kWla9AYO4iBi0rrUWQVVGRUI1cFr+V1UQ9z5PUadgPGldIl1Vv8CtyP48rzgt1NR3zHKhnbZvzlt0mX4DrTdZmhuFLmbNjS5LtaOGL7hVy+uoUfPrsTw5tzjRxF5cf4fQq4yR1a0+fEYNZxgojihFeOB7bHu0smDEyOxhLzspnULxuMuQkyMqrRakPVSz8buf7X1/AeofUOTvLHYvAYDkPlRWe1MY4LbV4VrI96XDNKjJs+iFiaQlczZ+z6Fs9+OIz73hrFsOZ8oxo4fpibrmwmdSfeQqD3AC7HSVznZY22AadEY4kH+0nmVm/MTRqnYrgwGoKGmmPTEW8DDvFxIBtIlFRfzMERTm/i8RD2pQqUYzANsmaMuKXWQ1cY2+LyPeazSVs3OW01qnvKqoQ1n82kns9mUocAv3bdLF4QA05rMCYijpMdVlgBQS3PkZdrOBDvZRuKckn1iZqagXfX1G44EZG1Pr/C3NSSBscuhNhs6Gq+G3+bKbPGEm3JUWg89kZX0prPZlIXuYnsvGQ7jQCHR2OJm7KZ1BsNwkSEgeOiscTCErmmRHODaG6qtA9H4U8U+0PTET+/jxu9v3dwkj0aH1Geh1LecgymBHMeKcF1NonmplRmn2UwuTAnj1nIrfO24uNchLAyjcbLVwOz90e8ZzsdDRwMvNFAc9YKnBmNJd4rgahYNDeI5qYKXVIjgH18NDHI5/f9PF8PNR3xn6lkuquC62MlsAbv2bXHluA6x0q0VAlXndYWIwZ38uUtP2R1PvxJiQiEuSkn/or33But+MvwW0l0+hj/YcCl0VjiS8JoIMxN/ff9KGC7Gp2vHYAvVnh9rHVfXrGT6YgPD9BYHe6WgxDNTWmrlSsO3+oDIpapubjoWtXc8Plsp4vwngp/bI2eUmfhL8vr5sAvXLeeMBoIc1PHfT/cZyhzJTGI8ua8UevQDi3ymbhyS2DXAK9xVx+1wYS5GXD+GzvEbiNWsFlbVyMKi3WVnAD9tDWqRk+peeBGnIR8XrELcE2RWZuFuRHmppZcUtvgvYp7taCc5RjWN79v+WhzCPD1AK/x626bwtyU0sQ1tsXQ1m62G7KGbtv6pE6VMDdlxbBGXH+uZuYuvEdjWDhRJDcIo4EwN/XZ96PwX0G60ihnOQa1gTp0fg6zx5iO+H4BGKt7A8cEIpsVE2YA1EVIs9XgLgraEs1NmRGNJQ7EX1G3WsdFONEU2mcE1c+FuZF+1lPf3XILR/got1AtaMYpHVPJ+X0eWOWj3ZHAz0xHfJCP+RwEXOm2JXluymXrbtLa3YjlGKwqOAEegfdCeDV/SnU1R78GFuM/guoMYW6kn3XU912Anetk3PcwHfFtK8zcLPTZ9r7A7aYj3u7BsIkAt7htIMxNWQTFzvugsO2YvEqYm3KdAKOxxInAifjLo7C21k+p2UzqEaADJ1yTCkZQmQZhGqu5n0Y0N5/ghIBO+dWAzYAjK7V+3OzM/wngMPxVYKbpiG9ZhGGzKfBP4PgApRDC3AwUn5RfMMLcUB531CXAdfh3SS2kPvQ31wH34l1/A/4jqFSDrNdq7qcSzc0n5RYOqiJdIAEk4DzcdbVVav3ch5Ot2e89uDfwoumIX7EhN5XpiA8yHfGf4pSx2DfguZQMxf2OkJuPcnku7PwbYW4GiJZoLPGNIgpn9my+ewN74STtswIoJFlPCfwux6l6PB5/VP5N0VjijH7qbonmBomWqmLsAYyps3U3HqckwwsVWh8zcOrT7RHA3xkBXAz8wHTEMziangyflsbZFdgR/5mIJUOxLzPXKBatacGSDMUU6X/dt8LXvxKYTf1ET70RjSUuwwkR38THnO4LXBeNJY7JZlKrRYsi0VI12PfJ+A8XrjYMx3HrvFCJ9aGS6S7TEb8b+ALBlVRowklUuIPUlqrGOlP5MAtWttNkNZxxU+t5C9/GyXBMHRk490djiQnABThCYa8GzgHA9cDJorkRzU0tMTduuYX98Zcgc/9SlDwwHfFdgZkeDx8WcHCJyzH0N7+34Ogcd6/xR6Vobjb4pDRASPPO6lbeWtlGs2WjG6t4Zi2vjzww0402os4MnEuBlM/N3EuIuGhuEM1NFeBQHNeGVwP4HyU0Hl4BXvXx/THAnpVaPyqZXgP8Bqf8CzVdHlJMmA3dBQpCNk8uGcHytU2ELaktVUOYB/y+jufmPBz/OGUMERfNDaK5qQJ8DWjz+N2PcbQlpdlRk2mDwxYXfGT7PbHC6+OPwIPC3NQ1bWHADvHA25sSbjyXVC0zNx8DN2YzqTfqOHvxfBy30nL8Z38eaIi4aG4QzU2FXVJb44huvWIBjri1lHgU78V+AfZ2XW8VWR+ugXYJ8BrC3FCXod9WpMDsD4bx5PvDGRQpNJpLCmqTuSkAD2YzqZuQ8gwUGSI+VjQ3ormp8jk+xF2vXtfHYyqZLqnLRSXTaWCujyZiOK63ijF7Kpl+G/iOTyPNz338ujA3JT4D/eaVWCPWlKpVFIC7gbMaqM8X4688A71CxK8LsMgmorkRzQ2liZKK+GB0Z5bpOh/2cehow4maqiizp5LpJ3ECF1aVeY6fxHGNCXMTNGytCLXk+HtmFH97Z1OGNuU/TeInqFbkgNuzmdS36lFEzPrZm9XAr/BXnqF3BNUNspREc1OlLqlxOPlRvCINPFGmy52JP9ZjguuCq+j6UMn0XcCpwLIyjdtc4CSgW5gbgo6QUoTCNh+uaiP57I40hzSmcUvN1Mr6WAKcl82kTqcxq4fPwNHfdAaQJXVDEVSiuUE0NxXEkXgvt6CBGa6epPST4N81tTmOC67i60Ml09OBo4G3SuyKehI4RCXT7wSkuRFGordhoyxDAfjuE+N4b3UbrSHbCQlvzGdotWtuluFERO3eCBqbfgycXwLT8a+/2VAElWhuRHNTKdamFTjKx4FrGfD3Ml/2Qz7uxwhwnOmIq2pg9lQyncLJXHwHDktOwKz7dcAXVTK9JLBoKWPsBUqFepWIpGFdUVZIYyzNd58Yz6MLRzK0KU+hJO4oY5QKYYy9QExKvOhqXgOuAnbJZlKnZjOpxTIsAPzS52mRAItsIpob0dwEiD0BP1WzX8N/Ychi8Vf8uYt3cV9VcaJWyfRSlUyfhJNA8UnA9rvt4mRj3k8l0+erZDofbLSUUW+60hsTdCXtWjg2GAMFrQg1F1hZsDjpsQnc/eZoRjTnSmTYuN1UFhj1puzHGzyFr3FPXK+4rMQ5wFbZTGpsNpNKilFDX/ZmHjAV+CCA5gYaQYVobhDNTelxGE55Aq/PkodVMl1WJlol028BL/loYiTBVwo3AfTrWZVMJ4A4DpPzMcWXxXnQNWomqmT6uVLcB2r0ruf+3Ao3/VgXcjaKkJ/WwiGLj5at4qqfnsD3Tj4IWxvCoQEeprSNURbq31fBv6+FtuGgbUrpgjIGQmENkQKzlozggid35uVlQxjeVFLDBgy2FW4K6ULu8kVzrr1UtmWBQCAQDNBF9xROgWEv+LFKpq8owTWNxtHl7AlsheNWG9xLiJzFYXv+rpLp+eUYp7CtzaPYhYtQwVC6CsUHH61EKYXWNnqApbSN1oTCIT78aBVRpcC4rxKYqyFlsCIFCGk+WNnGDS/swO/SW5HTiuHNOQpalZpYtrRdsG1tHpVbVSAQCAS1zEqqZHoRTqRl1URbhlVz9yzyzQuVFd7KGFvjw29ta8Og9hbue2gWZ5z0RTbbdOjAv2xFmDV/KfP+9RInjY1ALg9hE9x8WoByWcl8mDkfDeW+zKbc8+ZoFq5pZUhTnvawLr1hA1qpkGV0YaFq7p4l95pAIBAIkEjAYI2bJbNv6Ry9y7nTVajphybfqVHec98YY2hqCrHkgxUce+q1XHzekYzZdhSWApT63KgaV/SitWHu/He5sOMRjt/Y5q3RQ8l1hQirYMzUglasyEXIrGrllWUb8fyHw5i7bDCrcmEGNRU+0deUJQOxMVqFmyxj29OXzL6lU+41gUAgECB6smCNGwDdFL4Nu/tclAq7nfe8y2ttaG9r4o3MB5x09s0Mam9BKVdkvA7rRinnO6vXrKW5KcIdq8fwhwXbBZZbRgG2gW47RM5WGKNoCmlawzbRlhy2UaXV13xOSKwsbXfndFP4NrnPBAKBQIAwNwQfOrn//uEls6+eb4x9txVutjDGt4pXa0NrS4TBg1rR2mDbDjuj7T4vbbBtx1U0ZHAbzU1hCtpgG4U2BPKyjTObbWGbYc15hrfkaI84qQcKRpXXjDXGtsLNljH23UtmXz2f/fcPy70mEAgEAmFugjZuDjhAAwptXaELhbzrljJBGDhaa5Sin5dy9ToabRy+xnLNy6BeTnSUUwzTLpf7aX2sTaGQR1tXAMode4FAIBAIEOYmSONm2jTN5MnW4leueU2Z/OVWuCUQ9kZMy3WxNi2WMvnLF79yzWtMnuyMvUAgEAgEAwu53hgYIdvrQDN6Tp9uw+TQwjnXX6YLax9T4ZYwxhRkKQVm2BRUuCWsC2sfWzjn+stgcsgZc4FAIBAIBow43utrFYCuBiyMOF2DwXTbJxidz6hwkxg4gRk2TWGj8xnTbZ/gGM7ThbERCAQCQTGsTTswDe+ZmnMEk72cmomW+oSumjLVWjzthqVb7HzWcTqiZqpQ0zBj5wpuFJXAi2ETagobo5dbhfxx782/YSlTohbTEONGIBAIBH0NmDbg28Amff5rHLAX3lkbgLXAgsYVF012XCabj//eRFTrXUqFtteFtQWc6ppSQnygfk1HYxM2xn4D0/WNhS/dOKtnbGV4BAKBQLCeMgb/ArYvQfPv4lTeXtBgbikX06fbTJ4cWvjSjbN010d7aZ2fYUVaw4By3VRGluAGjZoCoKxIa1jr/Azd9dFeYtgIBAKBoMJ4F8jQgG6pzxo4TA4tnn/HUuBLo8edNxUVutgKhZu03Q3GFJwim0qYnJ7a4gYbpcJWuCWsdSGnC91XLnr5mqnO/4thIxAIBIKKRjM9Xe7K6FQVc/OphWP3VK9c9PI1U5W2J2idvx2svBVpCyvlFkcw2GC0m4O4cYwZjHb6DkqFlRVpC4OV1zp/u9L2BMew6an+KYaNQCAQCKhUHpplwN8baSD7EQor06PDWTj92leBU7YYd/6vtZ07CaOPRaltrFBTyBjt7PWmMfZwpcIKZSmlLLTOYYx+y9i5ey34w3sv/c/cT7VLSowagUAgEFQaLwJPiJW4TkyxmJxWPe6VUROmtIXNiglaMwmtJ2JZW2HMGIepqOshMyj1Olq/g2XNsixmFNSQ2UtmT+v81KiJG5AEfQKBQCCg0oLiVcA3VTL9FzFuBAKBQCAQlNu42Qx4PEDjRgN3qGT65EYbS0uWk0AgEAgE1CPh8CRwViMOpBg3AoFAIBDUFzTwEPBllUyvEeNGIBAIBAJBLWMNcCVwVKMaNtBvtJRAIBAIBAKqP89NF/AX4EcqmX6v0QdSjBuBQCAQCKhJzc1K4BXgz8DNjczUiHEjEAgEAkF1YjlwDbCxa+iYdby/CbwKvKOS6WUyZOvG/wd+wTDHAydXuwAAAABJRU5ErkJggg=="

ROOT = Path(__file__).parent
SRC = ROOT / "artikel"
OUT = ROOT / "_site"
BASE = "https://blog.bikininaja.com"
MAIN = "https://bikininaja.com"
BRAND = "BikininAja"
TAGLINE = "Jasa bikin website, aplikasi, dan game"
WIB = timezone(timedelta(hours=7))
PER_PAGE = 12
PREVIEW = "--preview" in sys.argv
MONTHS = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"]

def esc(s): return html.escape(str(s), quote=True)
def slugify(s):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s
def tgl_id(d): return f"{d.day} {MONTHS[d.month-1]} {d.year}"

# ---------- baca artikel ----------
def parse(path):
    raw = path.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw, re.S)
    if not m: raise ValueError("front matter (--- ... ---) tidak ditemukan")
    meta = {}
    for line in m.group(1).splitlines():
        if not line.strip() or line.strip().startswith("#"): continue
        k, _, v = line.partition(":")
        meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta, m.group(2).strip()

def to_dt(s):
    s = s.strip()
    for fmt in ("%Y-%m-%d %H:%M", "%Y-%m-%d"):
        try: return datetime.strptime(s, fmt).replace(tzinfo=WIB)
        except ValueError: pass
    raise ValueError(f"format tanggal salah: {s} (pakai YYYY-MM-DD atau YYYY-MM-DD HH:MM)")

def words(text): return len(re.findall(r"\w+", re.sub(r"[#*_>`|\-\[\]()!]", " ", text)))

def lint(meta, body, slug):
    errs, warns = [], []
    for f in ("judul", "ringkas", "tanggal", "kategori", "kata_kunci"):
        if not meta.get(f): errs.append(f"field '{f}' kosong")
    j, r, kw = meta.get("judul", ""), meta.get("ringkas", ""), meta.get("kata_kunci", "").lower()
    if len(j) > 60: errs.append(f"judul {len(j)} karakter (maks 60)")
    if r and not (70 <= len(r) <= 155): errs.append(f"ringkas {len(r)} karakter (harus 70-155)")
    if not re.search(r"^##\s", body, re.M): errs.append("tidak ada subjudul H2")
    if re.search(r"^#\s", body, re.M): errs.append("jangan pakai H1 di isi (judul sudah jadi H1)")
    for alt in re.findall(r"!\[(.*?)\]\(", body):
        if not alt.strip(): errs.append("ada gambar tanpa teks alt")
    n = words(body)
    if n < 700: errs.append(f"hanya {n} kata (minimal 700 agar bermanfaat)")
    first = " ".join(body.split("\n\n")[:2]).lower()
    if kw:
        if kw not in j.lower(): warns.append("kata kunci utama tidak ada di judul")
        if kw not in first: warns.append("kata kunci utama tidak ada di dua paragraf pertama")
        if slugify(kw).split("-")[0] not in slug: warns.append("slug tidak memuat kata kunci utama")
    if not re.search(r"\]\((https?://bikininaja\.com|/)", body): warns.append("belum ada tautan internal ke bikininaja.com atau artikel lain")
    if not re.search(r"\]\(https?://(?!bikininaja\.com|blog\.bikininaja\.com)", body): warns.append("belum ada tautan sumber luar")
    if len(re.findall(re.escape(kw), body.lower())) > max(8, n // 80) and kw: warns.append("kata kunci utama terlalu sering (kesan dijejali)")
    return errs, warns, n

def load():
    arts, skipped = [], []
    now = datetime.now(WIB)
    slugs = {}
    for p in sorted(SRC.glob("*.md")):
        try:
            meta, body = parse(p)
            slug = meta.get("slug") or slugify(p.stem)
            status = meta.get("status", "draf").lower()
            dt = to_dt(meta["tanggal"]) if meta.get("tanggal") else None
            errs, warns, n = lint(meta, body, slug)
            if slug in slugs: errs.append(f"slug ganda dengan {slugs[slug]}")
            slugs[slug] = p.name
            live = status == "terbit" and dt and dt <= now
            if not live and not PREVIEW:
                skipped.append((p.name, "belum tayang" if status == "terbit" else "status draf")); continue
            if errs and status == "terbit":
                skipped.append((p.name, "GAGAL CEK MUTU: " + "; ".join(errs))); continue
            if errs and PREVIEW: print(f"[cek mutu] {p.name}: " + "; ".join(errs))
            for w in warns: print(f"[saran] {p.name}: {w}")
            if dt is None: continue
            upd = to_dt(meta["diperbarui"]) if meta.get("diperbarui") else dt
            arts.append(dict(meta=meta, body=body, slug=slug, dt=dt, upd=upd, n=n, file=p.name))
        except Exception as e:
            skipped.append((p.name, f"GAGAL: {e}"))
    arts.sort(key=lambda a: a["dt"], reverse=True)
    return arts, skipped

# ---------- render ----------
CSS = """:root{--navy:#0F1B3D;--or:#FF8A2B;--bl:#1B2F6E;--serif:'Cormorant Garamond','Iowan Old Style',Georgia,serif;--bg:#FAF6F0;--card:#fff;--tx:#1b2440;--mut:#5b6580;--line:#e6e0d6}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font:17px/1.75 'Plus Jakarta Sans',system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--tx);background:var(--bg);-webkit-font-smoothing:antialiased}
a{color:var(--bl)}img{max-width:100%;height:auto;border-radius:12px}
.wrap{max-width:1100px;margin:0 auto;padding:0 20px}
header.top{background:#fff;border-bottom:1px solid var(--line);position:sticky;top:0;z-index:5}
header.top .wrap{display:flex;align-items:center;gap:20px;height:64px}
header.top img{height:36px;width:auto;border-radius:0;display:block}
header.top nav{margin-left:auto;display:flex;gap:18px;align-items:center;font-size:14.5px}.burger{display:none;margin-left:auto;background:none;border:1px solid var(--line);border-radius:10px;width:44px;height:44px;padding:0;cursor:pointer;flex-direction:column;justify-content:center;align-items:center;gap:5px}.burger span{display:block;width:20px;height:2px;background:var(--navy);border-radius:2px}
header.top nav a.cur{color:var(--navy);font-weight:700}header.top nav a{color:var(--mut);text-decoration:none;font-weight:500}header.top nav a:hover{color:var(--navy)}header.top nav a.btn{color:#fff}
.btn{display:inline-block;background:var(--or);color:#fff!important;font-weight:700;border-radius:10px;padding:10px 16px;text-decoration:none;font-size:15px}
.hero{margin-top:16px;padding:56px 48px;border-radius:28px;background:linear-gradient(135deg,#fff8f0 0%,#fdece1 58%,#f7e6ea 100%)}.hero h1{font-family:var(--serif);font-weight:700;font-size:clamp(38px,5.4vw,62px);line-height:1.02;margin:0 0 12px;color:var(--navy);letter-spacing:-.3px}
.hero p{margin:0;color:var(--mut);max-width:560px;font-size:17px}
h1,h2,.card h2,.cta h3{font-family:var(--serif);font-weight:700;font-variant-numeric:lining-nums;font-feature-settings:'lnum' 1}
.card{border-radius:20px}.card h2,.card h3{font-size:25px;line-height:1.15}
.card:hover{transform:translateY(-2px);box-shadow:0 12px 30px rgba(27,47,110,.1)}
.btn{border-radius:12px;box-shadow:0 8px 20px rgba(255,138,43,.25)}
article h1{font-size:clamp(34px,5vw,50px);line-height:1.06}article h2{font-size:32px;line-height:1.12}
.cta{background:linear-gradient(120deg,#0F1B3D,#1B2A5C);border-radius:22px}.cta h3{font-size:26px}
.rel h2{font-size:30px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:20px;padding:24px 0 8px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:22px;display:flex;flex-direction:column;gap:8px;text-decoration:none;color:inherit;transition:.15s}
.card:hover{transform:translateY(-2px);box-shadow:0 8px 24px rgba(15,27,61,.08)}
.card h2,.card h3{margin:0;font-size:20px;line-height:1.3;color:var(--navy)}
.card p{margin:0;color:var(--mut);font-size:15px;line-height:1.6}
.meta{font-size:13.5px;color:var(--mut);display:flex;gap:10px;flex-wrap:wrap}
.pill{background:#fff1e3;color:#b4520a;border-radius:99px;padding:2px 10px;font-weight:600;font-size:12.5px;text-decoration:none}
article{max-width:740px;margin:0 auto;padding:36px 20px 20px}
article h1{font-size:clamp(28px,4.6vw,40px);line-height:1.2;margin:10px 0 12px;color:var(--navy);letter-spacing:-.4px}
article h2{font-size:26px;line-height:1.3;margin:2em 0 .5em;color:var(--navy);scroll-margin-top:80px}
article h3{font-size:20px;margin:1.6em 0 .4em;color:var(--navy)}
article p,article li{margin:.8em 0}article ul,article ol{padding-left:1.3em}
article table{border-collapse:collapse;width:100%;font-size:15.5px;margin:1.2em 0;display:block;overflow-x:auto}
article th,article td{border:1px solid var(--line);padding:10px 12px;text-align:left}article th{background:#f3ece1}
article blockquote{border-left:4px solid var(--or);margin:1.2em 0;padding:.2em 1em;color:var(--mut);background:#fff;border-radius:0 10px 10px 0}
.lead{font-size:19px;color:var(--mut)}
.toc{background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 18px;margin:18px 0;font-size:15.5px}
.toc b{display:block;margin-bottom:4px;color:var(--navy)}.toc ol{margin:0;padding-left:1.2em}.toc li{margin:.25em 0}
.crumb{font-size:14px;color:var(--mut)}.crumb a{color:var(--mut)}
.cta{background:var(--navy);color:#fff;border-radius:18px;padding:26px;margin:36px 0;display:flex;gap:18px;align-items:center;flex-wrap:wrap}
.cta h3{color:#fff;margin:0 0 4px;font-size:21px}.cta p{margin:0;color:#c9d3f2}.cta div{flex:1;min-width:220px}
.rel{max-width:1100px;margin:0 auto;padding:10px 20px 20px}.rel h2{font-size:22px;color:var(--navy)}
.pager{display:flex;gap:10px;justify-content:center;padding:20px 0 40px}.pager a,.pager span{padding:8px 14px;border-radius:10px;border:1px solid var(--line);background:#fff;text-decoration:none;color:var(--navy);font-weight:600}
.pager span{background:var(--navy);color:#fff;border-color:var(--navy)}
footer{background:var(--navy);color:#c9d3f2;margin-top:40px;padding:30px 0;font-size:14.5px}footer a{color:#fff}
footer .wrap{display:flex;gap:16px;justify-content:space-between;flex-wrap:wrap}
@media(max-width:980px){.burger{display:flex}header.top nav{display:none;position:absolute;left:0;right:0;top:64px;background:#fff;border-bottom:1px solid var(--line);flex-direction:column;align-items:stretch;gap:0;padding:8px 20px 16px;margin:0;font-size:16px}header.top.open nav{display:flex}header.top nav a{padding:12px 0;border-bottom:1px solid var(--line)}header.top nav a.btn{margin-top:12px;text-align:center;border:0;padding:12px 16px}}
@media(max-width:640px){body{font-size:16.5px}.hero{padding:34px 22px;border-radius:22px}.hero h1{font-size:40px}}"""

def head(title, desc, canon, og_type="website", extra="", img=None):
    img = img or f"{BASE}/aset/og.png"
    return f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{canon}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="{og_type}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{img}"><meta property="og:locale" content="id_ID"><meta property="og:site_name" content="{BRAND} Blog">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{img}">
<link rel="icon" type="image/png" href="/aset/favicon.png"><link rel="alternate" type="application/rss+xml" title="{BRAND} Blog" href="{BASE}/rss.xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Cormorant+Garamond:ital,wght@0,600;0,700;1,600;1,700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/aset/blog.css">{extra}</head><body>
<header class="top"><div class="wrap"><a href="{MAIN}/" aria-label="{BRAND}"><img src="/aset/logo-header.png" alt="{BRAND}" width="182" height="36"></a>
<button class="burger" id="burger" aria-label="Menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span><span></span></button>
<nav id="mnav" aria-label="Menu utama"><a href="{MAIN}/#layanan">Layanan</a><a href="{MAIN}/#contoh">Contoh</a><a href="{MAIN}/jasa-iklan">Jasa iklan</a><a href="{MAIN}/studi-kasus">Studi kasus</a><a href="{MAIN}/faq">FAQ</a><a href="/" class="cur" aria-current="page">Blog</a><a href="{MAIN}/lacak">Lacak pesanan</a><a class="btn" href="{MAIN}/">Pesan sekarang</a></nav></div></header>
<script>document.getElementById('burger').addEventListener('click',function(){{var h=document.querySelector('header.top'),o=h.classList.toggle('open');this.setAttribute('aria-expanded',o)}})</script>"""

def foot():
    y = datetime.now(WIB).year
    return f"""<footer><div class="wrap"><div>© {y} {BRAND}. {TAGLINE}.</div><div><a href="{MAIN}/">bikininaja.com</a> · <a href="/rss.xml">RSS</a> · <a href="/sitemap.xml">Peta situs</a></div></div></footer></body></html>"""

def card(a, h="h2"):
    m = a["meta"]
    return f"""<a class="card" href="/{a['slug']}/"><div class="meta"><span class="pill">{esc(m['kategori'])}</span><span>{tgl_id(a['dt'])}</span><span>{max(1, round(a['n']/200))} menit baca</span></div><{h}>{esc(m['judul'])}</{h}><p>{esc(m['ringkas'])}</p></a>"""

def page_title(j): return j if len(j) > 47 else f"{j} | {BRAND}"

def render_body(body):
    md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "toc"], extension_configs={"toc": {"permalink": False, "toc_depth": "2"}})
    h = md.convert(body)
    toc_items = re.findall(r'<li><a href="#([^"]+)">(.*?)</a>', md.toc)
    h = re.sub(r'<img ', '<img loading="lazy" ', h)
    def ext(m):
        url = m.group(1)
        if re.match(r"https?://(?!(bikininaja\.com|blog\.bikininaja\.com))", url): return f'<a href="{url}" target="_blank" rel="noopener"'
        return m.group(0)
    h = re.sub(r'<a href="([^"]+)"', ext, h)
    return h, toc_items

def article_page(a, arts):
    m, slug = a["meta"], a["slug"]
    canon = f"{BASE}/{slug}/"
    h, toc = render_body(a["body"])
    toc_html = ""
    if len(toc) >= 3:
        toc_html = '<nav class="toc" aria-label="Daftar isi"><b>Isi artikel</b><ol>' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc) + "</ol></nav>"
    ld = [{"@context": "https://schema.org", "@type": "BlogPosting", "headline": m["judul"], "description": m["ringkas"],
           "datePublished": a["dt"].isoformat(), "dateModified": a["upd"].isoformat(), "inLanguage": "id-ID", "mainEntityOfPage": canon,
           "image": [f"{BASE}/aset/og.png"], "keywords": m.get("tag", ""), "articleSection": m["kategori"], "wordCount": a["n"],
           "author": {"@type": "Organization", "name": BRAND, "url": MAIN},
           "publisher": {"@type": "Organization", "name": BRAND, "logo": {"@type": "ImageObject", "url": f"{BASE}/aset/logo.png"}}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Blog", "item": BASE + "/"},
              {"@type": "ListItem", "position": 2, "name": m["kategori"], "item": f"{BASE}/kategori/{slugify(m['kategori'])}/"},
              {"@type": "ListItem", "position": 3, "name": m["judul"], "item": canon}]}]
    extra = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    tags = {t.strip().lower() for t in m.get("tag", "").split(",") if t.strip()}
    rel = [b for b in arts if b["slug"] != slug and (b["meta"]["kategori"] == m["kategori"] or tags & {t.strip().lower() for t in b["meta"].get("tag", "").split(",")})][:3]
    rel_html = ""
    if rel: rel_html = '<section class="rel"><h2>Baca juga</h2><div class="grid">' + "".join(card(b, "h3") for b in rel) + "</div></section>"
    upd = f' · diperbarui {tgl_id(a["upd"])}' if a["upd"].date() != a["dt"].date() else ""
    cta = f"""<aside class="cta"><div><h3>Mau dibikinin langsung?</h3><p>Ceritakan kebutuhanmu, kami kerjakan sampai jalan dan rawat setelahnya. Chat dulu, harga disesuaikan kebutuhanmu.</p></div><a class="btn" href="{MAIN}/">Pesan sekarang</a></aside>"""
    body = f"""{head(page_title(m['judul']), m['ringkas'], canon, 'article', extra)}
<article><p class="crumb"><a href="/">Blog</a> › <a href="/kategori/{slugify(m['kategori'])}/">{esc(m['kategori'])}</a></p>
<h1>{esc(m['judul'])}</h1><div class="meta"><span>{tgl_id(a['dt'])}{upd}</span><span>{max(1, round(a['n']/200))} menit baca</span><span>Oleh {BRAND}</span></div>
{toc_html}{h}{cta}</article>{rel_html}{foot()}"""
    return body

def list_page(arts, title, desc, canon_path, heading, sub, page=1, pages=1, base_path="/"):
    canon = BASE + canon_path
    lo = (page - 1) * PER_PAGE
    cards = "".join(card(a) for a in arts[lo:lo + PER_PAGE]) or "<p>Belum ada artikel.</p>"
    pager = ""
    if pages > 1:
        def link(i): return base_path if i == 1 else f"{base_path}halaman/{i}/"
        pager = '<div class="pager">' + "".join(f'<span>{i}</span>' if i == page else f'<a href="{link(i)}">{i}</a>' for i in range(1, pages + 1)) + "</div>"
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": f"{BRAND} Blog", "url": BASE + "/", "inLanguage": "id-ID", "publisher": {"@type": "Organization", "name": BRAND, "url": MAIN}}
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if canon_path == "/" else ""
    return f"""{head(title, desc, canon, 'website', extra)}<main class="wrap"><div class="hero"><h1>{esc(heading)}</h1><p>{esc(sub)}</p></div>
<div class="grid">{cards}</div>{pager}</main>{foot()}"""

def write(path, content):
    p = OUT / path; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(content, encoding="utf-8")

def main():
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir()
    for f in (ROOT / "aset").glob("*"): 
        (OUT / "aset").mkdir(exist_ok=True); shutil.copy(f, OUT / "aset" / f.name)
    (OUT / "aset").mkdir(exist_ok=True)
    (OUT / "aset" / "logo-header.png").write_bytes(base64.b64decode(LOGO_HEADER_B64))
    (OUT / "aset" / "blog.css").write_text(CSS, encoding="utf-8")
    if (ROOT / "CNAME").exists(): shutil.copy(ROOT / "CNAME", OUT / "CNAME")
    arts, skipped = load()
    for a in arts: write(f"{a['slug']}/index.html", article_page(a, arts))
    pages = max(1, math.ceil(len(arts) / PER_PAGE))
    sub = "Panduan praktis seputar website, aplikasi, game, dan iklan digital untuk UMKM dan pemilik usaha."
    for i in range(1, pages + 1):
        t = f"Blog {BRAND}: panduan website, aplikasi, dan iklan" if i == 1 else f"Blog {BRAND}, halaman {i}"
        write("index.html" if i == 1 else f"halaman/{i}/index.html", list_page(arts, t, sub, "/" if i == 1 else f"/halaman/{i}/", f"Blog {BRAND}", sub, i, pages))
    cats = {}
    for a in arts: cats.setdefault(a["meta"]["kategori"], []).append(a)
    for c, items in cats.items():
        s = slugify(c)
        write(f"kategori/{s}/index.html", list_page(items, f"{c}: artikel {BRAND}", f"Kumpulan artikel {c} dari {BRAND}.", f"/kategori/{s}/", c, f"Semua artikel kategori {c}."))
    urls = [(BASE + "/", max((a["upd"] for a in arts), default=datetime.now(WIB)))] + [(f"{BASE}/{a['slug']}/", a["upd"]) for a in arts] + [(f"{BASE}/kategori/{slugify(c)}/", max(x["upd"] for x in v)) for c, v in cats.items()]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{u}</loc><lastmod>{d.date().isoformat()}</lastmod></url>" for u, d in urls) + "</urlset>")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    ll = [f"# {BRAND} Blog", "", f"> Blog resmi {BRAND} ({MAIN}): panduan praktis seputar website, landing page, aplikasi, game web, dan iklan digital untuk UMKM dan pemilik usaha di Indonesia. Penulis: {BRAND} (Surabaya, Jawa Timur).", "", "Fakta singkat:", f"- Situs utama: {MAIN}", "- Kontak: WhatsApp +62 877-8172-5268 (https://wa.me/6287781725268)", f"- Tentang kami: {MAIN}/tentang", f"- Kontak dan lokasi: {MAIN}/kontak", f"- Peta situs: {BASE}/sitemap.xml", f"- RSS: {BASE}/rss.xml", "", "## Artikel"]
    for a in sorted(arts, key=lambda x: x["dt"], reverse=True):
        ll.append(f"- [{a['meta']['judul']}]({BASE}/{a['slug']}/): {a['meta'].get('ringkasan') or a['meta'].get('deskripsi') or ''}".rstrip(": ").rstrip())
    ll += ["", "## Kategori"] + [f"- [{c}]({BASE}/kategori/{slugify(c)}/)" for c in cats]
    ll += ["", "## Layanan di situs utama", f"- [Website dan landing page]({MAIN}/layanan/website-landing-page)", f"- [Lead Router (inbox WhatsApp)]({MAIN}/layanan/lead-router)", f"- [Otomatisasi Google Sheets]({MAIN}/layanan/otomatisasi-sheet)", f"- [Aplikasi dan Play Store]({MAIN}/layanan/aplikasi-play-store)", f"- [Jasa iklan]({MAIN}/jasa-iklan)", "", "## Optional", f"- [llms.txt situs utama]({MAIN}/llms.txt)", ""]
    write("llms.txt", "\n".join(ll))
    items = "".join(f"<item><title>{esc(a['meta']['judul'])}</title><link>{BASE}/{a['slug']}/</link><guid>{BASE}/{a['slug']}/</guid><pubDate>{a['dt'].strftime('%a, %d %b %Y %H:%M:%S +0700')}</pubDate><description>{esc(a['meta']['ringkas'])}</description></item>" for a in arts[:30])
    write("rss.xml", f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{BRAND} Blog</title><link>{BASE}/</link><description>{esc(sub)}</description><language>id-ID</language>{items}</channel></rss>')
    write("404.html", head("Halaman tidak ditemukan | " + BRAND, "Halaman yang kamu cari tidak ada.", BASE + "/404.html") + '<main class="wrap"><div class="hero"><h1>Halaman tidak ditemukan</h1><p>Coba kembali ke <a href="/">daftar artikel</a>.</p></div></main>' + foot())
    print(f"\nTerbit: {len(arts)} artikel")
    for n, why in skipped: print(f"  dilewati: {n} ({why})")
    if any("GAGAL" in w for _, w in skipped): print("PERHATIAN: ada artikel yang gagal cek mutu, lihat daftar di atas.")

if __name__ == "__main__": main()


# logo header ditanam di sini supaya cukup upload build.py (tanpa file terpisah)
