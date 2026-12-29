# Working with remote footage

Large recordings on a shared drive or cloud bucket are slow to download. Read only what you need.

## Scan

- Open the file once over HTTP range requests and keep that reader open. Opening it again for each frame re-reads the
  container index every time and is many times slower. Some hosts start refusing repeated opens.
- Sample a frame every few seconds for a contact sheet. Note the timestamps of moments worth a look.
- Keep a few readers in parallel at most.

## Cut

- Stream-copy the seconds you need (copy packets, do not re-encode). Cut a little wider than needed so you can trim
  on a keyframe later.
- Name each cut with its source and start time so you can go back.

## Shots from other cameras

Seek by range to the clip you want. Do not pull whole folders.

## Photos

- Resize to a working size, honour the camera's orientation tag and convert formats your editor cannot read.
- Keep one frame from each burst.
