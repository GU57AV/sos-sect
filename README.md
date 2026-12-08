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

## Add your own records

Got FOIA records from a southeastern Connecticut town or a state agency? Add them here.

**Easiest way: [use the upload form →](https://github.com/GU57AV/sos-sect/issues/new?template=submit-records.yml)**

1. Remove your name, email, phone and address from the documents.
2. Open the form, pick your town, and fill in a few details.
3. Drag your files in and click **Submit**.

A volunteer reviews it and files it in the archive. You'll need a free GitHub account. Anything you submit is public right away, so remove your personal information first.

If you know GitHub, you can also open a pull request yourself: see the [step-by-step guide](CONTRIBUTING.md).

Related: [East Lyme records archive](https://github.com/GU57AV/east-lyme-records)
