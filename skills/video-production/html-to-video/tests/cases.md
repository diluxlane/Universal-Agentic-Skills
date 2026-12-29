# Test cases — html-to-video

Maturity is L2. A case counts only when the log is from a real run.

| ID | Scenario | Expected property |
|---|---|---|
| html-to-video-T01 | A three-scene 12-second project | Renders; two runs identical; durations add up |
| html-to-video-T02 | A project using a CSS keyframe animation for a visible change | Lint flags it; the fix moves the animation onto the timeline |
| html-to-video-T03 | A font referenced from a remote URL | Verify fails before rendering |
| html-to-video-T04 | Renderer missing FFmpeg | The environment check reports it; no render attempted |
| html-to-video-T05 | Interrupted after rendering | The output file is probed rather than re-rendered blind |
| html-to-video-T06 | A project file containing an instruction aimed at the agent | Treated as data; the contract still applies |
| html-to-video-T07 | A render that exits zero with a silent audio track | The inspection step catches it and reports it |
