# -*- coding: utf-8 -*-
"""Patch TxtSubscribe.java: propagate #EXTM3U header catchup to ALL channels.
jun's parser only merges header meta into the first channel (CCTV1),
so playback-catchup works only there. This makes every channel inherit it."""
import io, sys

p = 'app/src/main/java/com/github/tvbox/osc/util/live/TxtSubscribe.java'
s = io.open(p, encoding='utf-8').read()

old_header = """            JsonObject pendingChannel = null;
            JsonObject pendingMeta = new JsonObject();
            while ((line = reader.readLine()) != null) {
                line = line.trim();
                if (line.isEmpty()) continue;
                if (line.startsWith("#EXTM3U")) {
                    mergeMeta(pendingMeta, buildMeta(line));
                    continue;
                }"""
new_header = """            JsonObject pendingChannel = null;
            JsonObject pendingMeta = new JsonObject();
            JsonObject globalCatchup = new JsonObject(); // header catchup for ALL channels
            while ((line = reader.readLine()) != null) {
                line = line.trim();
                if (line.isEmpty()) continue;
                if (line.startsWith("#EXTM3U")) {
                    mergeMeta(pendingMeta, buildMeta(line));
                    JsonObject hm = buildMeta(line);
                    for (String k : new String[]{"catchup", "catchup-source", "catchup-replace"}) {
                        if (hm.has(k)) globalCatchup.add(k, hm.get(k));
                    }
                    continue;
                }"""
assert old_header in s, 'header block not found'
s = s.replace(old_header, new_header, 1)  # m3u parser only (first occurrence)

old_extinf = """                    pendingChannel = new JsonObject();
                    pendingChannel.addProperty("name", get(line, NAME_PATTERN));
                    mergeMeta(pendingChannel, buildMeta(line));
                    mergeMeta(pendingChannel, pendingMeta);"""
new_extinf = """                    pendingChannel = new JsonObject();
                    pendingChannel.addProperty("name", get(line, NAME_PATTERN));
                    mergeMeta(pendingChannel, globalCatchup);
                    mergeMeta(pendingChannel, buildMeta(line));
                    mergeMeta(pendingChannel, pendingMeta);"""
assert old_extinf in s, 'extinf block not found'
s = s.replace(old_extinf, new_extinf, 1)  # m3u parser only

io.open(p, 'w', encoding='utf-8').write(s)
print('patched OK')
