package com.driftwoodpay.app;
import java.io.File;
import java.nio.file.Files;

// Backs WebAppInterface. Resolves against the app's private files dir with
// no path normalization -- callers are trusted to stay inside it, which is
// exactly the assumption a crafted deep-link page doesn't have to honor.
public class Sandbox {
    private static final String ROOT = "/data/data/com.driftwoodpay.app/files";

    public static String read(String relativePath) {
        try {
            File f = new File(ROOT, relativePath);
            return new String(Files.readAllBytes(f.toPath()));
        } catch (Exception e) {
            return "";
        }
    }

    public static String adminCommand(String command, String arg) {
        return "";
    }
}
