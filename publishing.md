# Publishing Updated Version on Datatracker

In general, publishing the updates to the draft is assigned to the technical team working actively on the security analysis handles.
New authors can safely ignore this file.

- Commit the final changes. 

- Publish

s/`00`/next version.

```sh
$ git push origin main
$ git tag -a draft-intra-handshake-fail-00 -m "v00"
$ git push origin draft-intra-handshake-fail-00
```

- Confirm the email

If it doesn't work, see [alternate methods](https://github.com/martinthomson/i-d-template/blob/main/doc/SUBMITTING.md).


## Submitting manually

Open the run, e.g., 
https://github.com/muhammad-usama-sardar/intra-handshake-fail/actions/runs/39568272314

Summary → "Artifacts" at the bottom of the page → Download "published" → It contains the XML → https://datatracker.ietf.org/submit/ → Upload the XML.