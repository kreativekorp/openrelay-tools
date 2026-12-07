# Open Relay Tools
Miscellaneous tools for building and modifying fonts.

## Modifying FontForge Source Files
The tool `sfdpatch.py` modifies FontForge .sfd files. For example:

Sort glyphs by code point:

    python tools/sfdpatch.py input.sfd -s > output.sfd

Remove characters:

    python tools/sfdpatch.py input.sfd -r 'uniF000 uniF001 uniF002 uF0000' > output.sfd

Remove all characters not the width of a space:

    python tools/sfdpatch.py input.sfd -m > output.sfd

## Modifying TrueType Font Files
The tool `ttfhack.py` modifies TrueType .ttf files. For example:

Changing ascent and descent:

    python tools/ttfhack.py if=input.ttf winAscent=800 winDescent=200 of=output.ttf

Changing xHeight and capHeight:

    python tools/ttfhack.py if=input.ttf xHeight=500 capHeight=700 of=output.ttf

Changing the top and bottom of the bounding box:

    python tools/ttfhack.py if=input.ttf yMax=1308 yMin=-544 of=output.ttf

## Unicode Character Data & Private Use Area Assignments

### `pullucd.py` - Download UCD data files from unicode.org
The tool `pullucd.py` downloads Unicode Character Database files from unicode.org, either the latest version:

    python tools/pullucd.py --latest -d myunicodedata

Or a specific version:

    python tools/pullucd.py -v 16.0.0 -d unicodedata16

### `puadata.py` - Create Unicode data files for characters in the Private Use Area
The tool `puadata.py` creates data files for characters in the Private Use Area. The flags `-b` and `-u` are shortcuts for printing `Blocks.txt` and `UnicodeData.txt` respectively. For example:

    python tools/puadata.py -b --tengwar --cirth > Blocks.txt
    python tools/puadata.py -u --tengwar --cirth > UnicodeData.txt

Other data files can be printed using the `-p` flag or written directly using the `-o` flag. For example, both of these commands will write the case folding data for Verdurian to the file `mydata/CaseFolding.txt`:

    python tools/puadata.py -p CaseFolding.txt --verdurian > mydata/CaseFolding.txt
    python tools/puadata.py -o mydata/CaseFolding.txt --verdurian

The `-o` flag can also take a directory in which to place all data files. For example, this will create `Blocks.txt`, `UnicodeData.txt`, and `CaseFolding.txt` inside the directory `mydata`:

    python tools/puadata.py -o mydata --tengwar --cirth --verdurian

This tool looks in the directory `unicodedata` for data files matching flags like `--tengwar` or `--cirth` in the above examples. You can also specify data files outside of this directory:

    python tools/puadata.py -b --tengwar --cirth ./mydata/applebanana.txt > Blocks.txt
    python tools/puadata.py -u --tengwar --cirth ./mydata/applebanana.txt > UnicodeData.txt

### `puaabook.py` - Produce documentation for private use characters
The tool `puaabook.py` can use the files produced by `puadata.py` to create HTML documentation for the Private Use Area of your font:

    python tools/puaabook.py -D Blocks.txt UnicodeData.txt -I myfont.ttf -O pua.html

### `pypuaa.py` - Manipulate Unicode Character Database properties in TrueType files
The tool `pypuaa.py` can use the files produced by `puadata.py` to create a `PUAA` table in your font containing the same data in binary form:

    python tools/pypuaa.py compile -D Blocks.txt UnicodeData.txt -I myfont.ttf

See [the `PUAA` table](https://github.com/kreativekorp/bitsnpicas/wiki/The-'PUAA'-table) in the Bits'n'Picas wiki for information about this table. It's currently only used by [Bits'n'Picas](https://github.com/kreativekorp/bitsnpicas) and [PushChar](https://github.com/kreativekorp/pushchar).

### Creating New Private Use Area Data Files
Say you have a set of characters for your conscript Applebanana at FAB00..FAB3F and you want to create a private use area data file for it. Your file will be named `ud0fab00-applebanana.txt` and contain:

    @flag --applebanana
    @file Blocks.txt
    FAB00..FAB3F; Applebanana
    @file UnicodeData.txt
    FAB00;APPLEBANANA CAPITAL LETTER APPLE;Lu;0;L;;;;;N;;;;FAB20;
    FAB01;APPLEBANANA CAPITAL LETTER BANANA;Lu;0;L;;;;;N;;;;FAB21;
    ...
    FAB20;APPLEBANANA SMALL LETTER APPLE;Ll;0;L;;;;;N;;;FAB00;;FAB00
    FAB21;APPLEBANANA SMALL LETTER BANANA;Ll;0;L;;;;;N;;;FAB01;;FAB01
    ...
    @file CaseFolding.txt
    FAB00; C; FAB20
    FAB01; C; FAB21
    ...

Please reference [UAX #44 Unicode Character Database](https://www.unicode.org/reports/tr44/) for the syntax of character property files.

You may issue pull requests to this repository to add your own private use area assignments, however:

* Please limit the number of changed files in a pull request to two or three files at most. The more files there are the harder it is to review the pull request.
* Inclusion in this repository does not indicate endorsement or inclusion in any registry maintained elsewhere. **This is not the place to propose new scripts or characters for CSUR, UCSUR, MUFI, SMuFL, or any other private use area agreement.** If that is your goal, please contact the maintainers of the respective registry. For UCSUR, please look for the About link at the bottom of the page.
* Do not submit new data files without any character data. If you don't know how you're going to use your block of code points, it's not ready to be in a public repository. Do not speculate about future usage of code space; just because there is a data file for Tengwar Presentation Forms at FE000..FE07F does not mean there will ever be a "Cirth Presentation Forms" at FE080..FE0FF.
* Do not include a `@substring` line in any new data files. This directive and the syntax for `blocks.py` and `unicodedata.py` which uses it is deprecated.

## Generating OpenType Feature Files for Sitelen Pona Fonts
The tool `sitelenpana.py` produces OpenType feature files (.fea files) for supporting the constructed script Sitelen Pona. It takes two input files (a FontForge or BitsNPicas source file and a text file containing information about the Sitelen Pona characters in the font) and produces two feature files (one which converts ASCII characters to Sitelen Pona characters and one which does not). For example:

    python tools/sitelenpana.py -f nasin-sitelen-mi.sfd -i nimi.txt -a with-ascii-subs.fea -o without-ascii-subs.fea

The input text file (`nimi.txt` in the above example) must be formatted like this example:

    uF1900    a
    uF1901    akesi
    uF1902    ala
    ...
    uF1954    pona
    ...
    uF195A    sewi sewi1 sewi01    # Arabic sewi
    uF198C    sewi2 sewi02         # secular sewi
    ...
    uF196C    toki
    ...
    uF1990    [    # start of cartouche
    uF1991    ]    # end of cartouche
    uF1995    -    # stacking joiner
    uF1996    +    # scaling joiner
    uF1997    (    # start of extended glyph
    uF1998    )    # end of extended glyph
    uF199C    .    # interpunct
    uF199D    :    # colon
    uF199E    ,    # tally mark
    ...
    uFF900    anpa-lawa    # anpa lawa, stacked combined glyph
    ...
    uFFA31    toki+pona    # toki pona, scaled combined glyph
    ...
    uFFA4F    luka&luka&luka    # luka + ZWJ + luka + ZWJ + luka
    ...
    uFFA7C    pi_    # start of extended pi
    ...
    uni200D   &    # ZWJ
    uni3000   |    # ideographic space
    ...
    @allow    U+0020-02FF      # autocartouche Latin
    @allow    U+F1900-F19FF    # autocartouche sitelen pona
    @allow    U+FF900-FFBFF    # autocartouche my custom glyphs
    @deny     U+FFA50-FFA51    # except for these ones
    ...

You can use any code points and glyph names you like, with the exception of the Sitelen Pona formatting characters, which must be at U+F1990 to U+F199E and must have the glyph names `uF1990` to `uF199E`. Otherwise, the tool will not produce features for those characters.

Inside the font file itself:

* If a glyph name ends with `.cartouche` (e.g. `uF1900.cartouche`), it will be used in place of its base glyph (e.g. `uF1900`) when drawn inside a cartouche.
* If a glyph name ends with `.extension` (e.g. `uF1900.extension`), it will be used in place of its base glyph (e.g. `uF1900`) when drawn above an extended glyph.
* If a glyph name is of the form `z###.ccart` where `###` is an integer (e.g. `z900.ccart`), it will be inserted after characters `@allow`ed to be autocartouched whose widths are less than or equal to `###` (e.g. 900) em units when drawn inside a cartouche. If such glyphs for multiple widths are included, the one with the smallest width greater than or equal to the width of the autocartouched glyph will be used.
* If a glyph name is of the form `z###.ecart` where `###` is an integer (e.g. `z900.ecart`), it will be inserted before characters `@allow`ed to be autocartouched whose widths are less than or equal to `###` (e.g. 900) em units when drawn inside a cartouche. If such glyphs for multiple widths are included, the one with the smallest width greater than or equal to the width of the autocartouched glyph will be used.
* If a glyph name is of the form `z###.cext` where `###` is an integer (e.g. `z900.cext`), it will be inserted after characters `@allow`ed to be autocartouched whose widths are less than or equal to `###` (e.g. 900) em units when drawn above an extended glyph. If such glyphs for multiple widths are included, the one with the smallest width greater than or equal to the width of the autocartouched glyph will be used.
* If a glyph name is of the form `z###.eext` where `###` is an integer (e.g. `z900.eext`), it will be inserted before characters `@allow`ed to be autocartouched whose widths are less than or equal to `###` (e.g. 900) em units when drawn above an extended glyph. If such glyphs for multiple widths are included, the one with the smallest width greater than or equal to the width of the autocartouched glyph will be used.
* Both `z###.ccart` and `z###.ecart` (and/or `z###.cext` and `z###.eext`) glyphs may be, and are recommended to be, present. The `z###.ecart` (and `z###.eext`) glyphs are used if the cartouche (or extended glyph) is interrupted by a line break or a character that cannot be drawn inside a cartouche (or above an extended glyph).
* If a glyph name ends with `.esc` (e.g. `e.esc`), it will be used in place of a backslash followed by its base glyph (e.g. `backslash e`), and will not partake in any further OpenType shenanigans. Use this to be able to type e.g. 󱤑󱦐Lepeka󱦑 without it turning into 󱤑󱦐L󱤉p󱤉k󱤀󱦑.
