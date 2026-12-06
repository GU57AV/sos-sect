# SOS-SECT FOIA Records

Public records obtained under the Connecticut Freedom of Information Act (C.G.S. §§ 1-200 et seq.) from towns, cities and boroughs in southeastern Connecticut and from state agencies.

The records are posted as received. Where a copy has been redacted, it is only to remove the requester's personal information, and the redaction is noted in that request's `request.md`.

## Layout

```
state/<agency>/<YYYY-MM-DD>_<subject-or-tracking-no>/
towns/<town>/<YYYY-MM-DD>_<subject>/
```

Each request folder contains:

| File | What it is |
|---|---|
| `request.md` | What was asked, of whom, when, and the status of the response |
| records | The documents as received (or a redacted public copy, noted in `request.md`) |
| `SHA256SUMS` | Checksums of every file in the folder, so anyone can confirm a document hasn't changed |

To verify a folder: `cd` into it and run `sha256sum -c SHA256SUMS`.

## Coverage

Towns follow the member list of the [Southeastern Connecticut Council of Governments](https://secogct.gov/board-committees):

| Town | Folder |
|---|---|
| Bozrah | [towns/bozrah](towns/bozrah) |
| Colchester | [towns/colchester](towns/colchester) |
| East Lyme | [towns/east-lyme](towns/east-lyme) |
| Franklin | [towns/franklin](towns/franklin) |
| Griswold | [towns/griswold](towns/griswold) |
| Groton (City) | [towns/groton-city](towns/groton-city) |
| Groton (Town) | [towns/groton-town](towns/groton-town) |
| Jewett City (Borough) | [towns/jewett-city-borough](towns/jewett-city-borough) |
| Lebanon | [towns/lebanon](towns/lebanon) |
| Ledyard | [towns/ledyard](towns/ledyard) |
| Lisbon | [towns/lisbon](towns/lisbon) |
| Montville | [towns/montville](towns/montville) |
| New London | [towns/new-london](towns/new-london) |
| North Stonington | [towns/north-stonington](towns/north-stonington) |
| Norwich | [towns/norwich](towns/norwich) |
| Preston | [towns/preston](towns/preston) |
| Salem | [towns/salem](towns/salem) |
| Sprague | [towns/sprague](towns/sprague) |
| Stonington (Town) | [towns/stonington-town](towns/stonington-town) |
| Stonington (Borough) | [towns/stonington-borough](towns/stonington-borough) |
| Waterford | [towns/waterford](towns/waterford) |
| Windham | [towns/windham](towns/windham) |

State agency records are under [state/](state).

## Contributing a record

1. Copy [templates/request.md](templates/request.md) into a new folder named `YYYY-MM-DD_subject` under the right town or agency.
2. Add the records as received. Remove your own name, email, phone and address; leave everything else as produced.
3. Generate checksums: `sha256sum * > SHA256SUMS` (run inside the folder, after the last file is added).
4. Open a pull request.

Related: [East Lyme records archive](https://github.com/GU57AV/east-lyme-records)
