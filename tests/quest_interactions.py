"""Exercise real IWER input events against the local Quest build, without a headset."""
import os
import quest_browser as qa

def run(page, origin):
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    qa.emulator(page, origin)
    page.goto(origin + "/vr/")
    enter = page.locator("#enterVR")
    qa.expect(enter).to_be_enabled(timeout=60000)
    enter.click()
    qa.await_event(page, "first-scene-frame")
    page.wait_for_function("window.questDevice && __tourDebug.xrActive")
    # Place only the simulated observer by P11. The model and controls are unmodified.
    page.evaluate("""() => {
        const app = __tourDebug;
        app.scene.activeCamera.position.copyFrom(app.world([1.6, 7.8, 1.55]));
        window.qaDoor = app.model.doors.find(d => d.id === 'DOOR_P11_PIVO');
    }""")
    page.wait_for_function("""qaDoor && qaDoor.fraction === 0 &&
        __tourDebug.model.nearestDoor(__tourDebug.scene.activeCamera.position) === qaDoor""")

    def press(name):
        update = "value => questDevice.controllers.right.updateButtonValue(...value)"
        page.evaluate(update, [name, 1])
        page.wait_for_timeout(220)
        page.evaluate(update, [name, 0])
        page.wait_for_timeout(250)

    def aim(x, y):
        # Use the center of the button in the panel's 1024 x 768 design space.
        page.evaluate("""([x,y]) => {
            const h = questDevice.position, c = questDevice.controllers.right;
            c.quaternion.set(0, 0, 0, 1);
            c.position.set(h.x + (x-512)*1.44/1024, h.y - .05 + (384-y)*1.08/768, h.z - .25);
        }""", [x, y])
        page.wait_for_timeout(270)
        press("trigger")

    page.wait_for_timeout(500)
    press("trigger")
    page.wait_for_function("qaDoor.fraction === 1", timeout=6000)
    press("squeeze")
    page.wait_for_function("__tourDebug.scene.getMeshByName('UI_VR_INSPECAO').isEnabled()")
    for i in range(5):
        code = "R0" + str(i + 1)
        aim(122 + i*194, 210)
        page.wait_for_function("code => __tourDebug.inspection.selected === code", arg=code, timeout=4500)
        for x, state in [(397, 'CORR'), (150, 'PROB')]:
            aim(x, 620)
            page.wait_for_function("a => __tourDebug.model.states[a[0]] === a[1]",
                                   arg=[code, state], timeout=4500)
        print(code, "CORR / PROB", flush=True)
    page.evaluate("questSession.end()")
    qa.expect(enter).to_have_text("Entrar em VR")
    assert not errors, errors

if __name__ == "__main__":
    server, url = qa.start_server(qa.ROOT / "dist")
    try:
        with qa.sync_playwright() as pw:
            b = pw.chromium.launch(executable_path=os.environ["CHROME_PATH"], args=["--enable-unsafe-swiftshader"])
            run(b.new_page(), url)
            b.close()
    finally:
        server.shutdown()
        server.server_close()
