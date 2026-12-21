# Moving one classroom display

In [display.json](display.json), the teacher can cast and the guest network can't reach the display. The student test still allows casting. In this example the school wants only staff to cast, so stop the rollout.

Check which SSID the test device joined and which network it landed on. Review the display's access settings and the rules for discovery and the casting session separately. If classroom use is affected, restore the previous display assignment and retest.

Run `python tools/check_example.py` from the repo root. It checks the fictional observations against the expected decision. Change the student result to `deny` and the decision to `proceed` to exercise the other outcome. No traffic goes to a controller or device.
