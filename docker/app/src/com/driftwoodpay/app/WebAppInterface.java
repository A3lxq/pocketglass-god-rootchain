package com.driftwoodpay.app;

// Exposed to any page the help WebView loads via addJavascriptInterface("Android", this).
// Meant only for first-party help-center pages served from driftwoodpay's own CDN --
// but the WebView that loads this bridge is reachable from ANY external deep link
// (driftwoodpay://help?url=<attacker-controlled>), and neither method below checks
// where the page it's being called from actually came from.
public class WebAppInterface {
    // Attach-a-screenshot-to-ticket helper. Takes a path relative to this app's
    // private sandbox and returns its contents to the calling page. No path
    // normalization -- ../ segments are never rejected.
    public String readLocalFile(String relativePath) {
        return Sandbox.read(relativePath);
    }

    // Internal support-tooling command channel, added later for on-device
    // diagnostics. Still reachable from the same unrestricted bridge.
    public String postAdminCommand(String command, String arg) {
        return Sandbox.adminCommand(command, arg);
    }
}
