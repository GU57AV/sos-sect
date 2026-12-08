# How to add your FOIA documents

Got records back from a town or the state? You can add them here. You don't need to know how to code.

## The easy way: the upload form

1. Make a free GitHub account at [github.com/signup](https://github.com/signup), if you don't have one.
2. Remove your own name, email, phone, address and signature from the documents (see the privacy section below).
3. Open the **[upload form](https://github.com/GU57AV/sos-sect/issues/new?template=submit-records.yml)**.
4. Pick your town, fill in the boxes, and drag your files into the **Documents** box. Wait for each file to finish uploading.
5. Click **Submit**.

That's all. A volunteer checks it and files it in the archive, and you'll get an email when it's done.

**One thing to know:** what you submit on the form is public right away, before anyone reviews it. Take your personal information out first.

---

## The other way: a pull request

If you'd rather nothing be public until it's reviewed, or you're comfortable with GitHub, you can send a pull request instead. The rest of this guide walks through it.

It works like handing in a paper for review. You make your own copy of the archive, add your documents to the copy, and then ask for them to be added to the real one. That request is called a **pull request**.

---

## Before you start: protect your privacy

Everything here is public, so take your personal information out first.

- **Remove your own** name, email, phone number, home address and signature from the documents. Cover them up, or replace them with `[requester]`.
- **Check the file's hidden info.** In a PDF, open File → Properties (or Document Properties). If the "Author" field shows your name, clear it and save.
- **Watch for other people's private information.** If the records include something like a Social Security number, medical information, or a private person's home address, don't upload them. Open the pull request anyway and say what you found, and we'll work out what to do.
- **Change nothing else.** Leave the records exactly as the agency sent them.

---

## Step 1: Make a free GitHub account

Go to [github.com/signup](https://github.com/signup) and sign up. If you'd rather not use your real name, pick a username that doesn't show it.

## Step 2: Find the right folder

On this repository's main page:

- For a **town**, click `towns`, then your town (for example `east-lyme`).
- For a **state agency** (like CTDOT), click `state`. If there's no folder for that agency yet, that's fine: you'll create one in the next step.

## Step 3: Create a folder for your request and fill in the form

Each request gets its own folder, named by the date you sent the request plus a few words about it, like `2026-11-24_speed-camera-contract`. Use dashes, not spaces.

1. Click **Add file** (top right), then **Create new file**.
2. In the name box, type your folder name, then a slash `/`, then `request.md`. For example:
   `2026-11-24_speed-camera-contract/request.md`
   When you type the slash, GitHub turns the first part into a folder.
3. Open [templates/request.md](templates/request.md) in another tab and copy everything in it.
4. Paste it into the big text box and fill in the blanks: who you asked, when, what you asked for, and what they sent back.

## Step 4: Save it as a proposal

1. Scroll down (or click **Commit changes…**).
2. GitHub will say you don't have permission to edit this repository and will offer to make you your own copy, called a **fork**. That's expected. Click **Propose changes**.
3. GitHub shows a page called **Comparing changes**. Don't click "Create pull request" yet. Go back to your new folder first and add your documents.

> Lost? Go to your GitHub profile, open **Repositories**, and you'll see your copy of `sos-sect`. Your new folder is inside it.

## Step 5: Upload your documents

1. In your copy, look at the branch button at the top left (it usually says `main`). Click it and pick the branch GitHub made for you, usually `patch-1`. Your new folder only shows up on that branch. Then open the folder.
2. Click **Add file**, then **Upload files**.
3. Drag your PDFs or other files into the box.
4. Under **Commit changes**, make sure **Commit directly to the `patch-1` branch** is selected (or whatever your branch is called). Then click **Commit changes**.

## Step 6: Send your pull request

1. At the top of your copy, GitHub shows a yellow bar that says your branch has recent changes. Click **Compare & pull request**.
   (No yellow bar? Click the **Pull requests** tab, then **New pull request**, and pick your branch.)
2. Give it a short title, like *"East Lyme: speed camera contract records."*
3. In the description, add anything we should know, such as "they withheld two pages" or "this is the second batch."
4. Click **Create pull request**.

That's it. You're done.

## Step 7: What happens next

- Someone checks the documents for personal information and puts them in the right place.
- If something needs fixing, they'll leave a comment on your pull request, and GitHub will email you.
- When it's approved, your documents go into the archive. We also add a `SHA256SUMS` checksum file, so anyone can later confirm the documents were never changed.

---

## Questions

Not sure about something? Open an [issue](https://github.com/GU57AV/sos-sect/issues) and ask, or open the pull request with what you have and say what you're unsure about. A half-finished pull request is fine. We can help finish it.
