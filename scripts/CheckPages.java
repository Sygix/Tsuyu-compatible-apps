/*
 * Copyright (C) 2026 Sygix
 * SPDX-License-Identifier: AGPL-3.0-or-later
 */

import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.net.URI;
import java.net.URISyntaxException;
import java.nio.charset.StandardCharsets;
import java.util.Locale;
import java.util.regex.Pattern;

class CheckPages {
    private static final Pattern APK_SUFFIX =
            Pattern.compile("\\.apk[\\p{javaWhitespace}\\p{javaSpaceChar}]*\\z",
                    Pattern.CASE_INSENSITIVE | Pattern.UNICODE_CASE);

    public static void main(String[] args) throws Exception {
        try (var input = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8))) {
            String page;
            int entry = 0;
            while ((page = input.readLine()) != null) {
                entry++;
                if (!valid(page)) {
                    System.err.println("Expected a valid official HTTPS page at entry " + entry);
                    System.exit(1);
                }
            }
        }
    }

    private static boolean valid(String page) {
        final URI uri;
        try {
            uri = new URI(page).normalize();
        } catch (URISyntaxException invalid) {
            return false;
        }
        var host = uri.getHost();
        var port = uri.getPort();
        if (!"https".equalsIgnoreCase(uri.getScheme()) || host == null || host.length() > 253
                || !host.contains(".") || uri.getRawUserInfo() != null || port < -1 || port == 0 || port > 65535
                || uri.getRawAuthority().endsWith(":")) {
            return false;
        }
        for (String segment : uri.getPath().split("/")) {
            int params = segment.indexOf(';');
            var file = params < 0 ? segment : segment.substring(0, params);
            if (APK_SUFFIX.matcher(file).find()) {
                return false;
            }
        }
        var ascii = uri.toASCIIString();
        var remainder = ascii.substring(ascii.indexOf(uri.getRawAuthority()) + uri.getRawAuthority().length());
        var authority = host.toLowerCase(Locale.ROOT) + (port > 0 && port != 443 ? ":" + port : "");
        return ("https://" + authority + remainder).length() <= 1024;
    }
}
