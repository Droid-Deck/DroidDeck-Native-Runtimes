package com.droiddeck.launcher.ports

import java.io.File
import org.json.JSONArray
import org.json.JSONObject
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner

@RunWith(RobolectricTestRunner::class)
class ExportPortsTest {
    @Test fun export() {
        fun input(name: String) = File("/tmp/dd-ports/$name-full.json")
        val plans = input("plans").bufferedReader().use { PortCatalog.androidPlans(it) }
        val a = PortCatalog.fromRecompa(JSONObject(input("recompa").readText()), listOf("arm64-v8a", "armeabi-v7a"))
        val b = PortCatalog.fromDecompBuddy(JSONObject(input("buddy").readText()), plans)
        val rows = PortCatalog.withForkOverrides(PortCatalog.merge(a,b))
        val entries = JSONArray()
        rows.forEach { p ->
            val forks = JSONArray()
            p.apks.forEach { f ->
                forks.put(JSONObject().put("repo", f.repo).put("tag", f.tag).put("asset", f.fileName))
            }
            entries.put(JSONObject().put("id",p.id).put("game",p.game).put("name",p.name)
                .put("feeds",JSONArray(p.sources)).put("steam",JSONArray(p.steamAppIds.toList()))
                .put("origin",p.origin).put("forks",forks).put("needs",p.needs.size))
        }
        File("/tmp/dd-ports/export.json").writeText(JSONObject().put("recompa",a.size)
            .put("buddy",b.size).put("entries",entries).toString(2))
    }
}
