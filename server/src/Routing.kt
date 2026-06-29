package com.lucaslpmoura


import io.ktor.http.ContentType
import io.ktor.server.application.*
import io.ktor.server.plugins.origin
import io.ktor.server.response.*
import io.ktor.server.routing.*
import kotlinx.serialization.json.Json
import java.io.File

import kotlin.concurrent.timer
fun Application.configureRouting() {
    routing {
        get("/") {
            logEntry(call, "/")
            call.respondFile(File("resources/index.html"))

        }
        get("/5kB") {
            val start = System.nanoTime()
            logEntry(call, "/5kB")
            call.respondFile(File("resources/5kB.html"))
            val elapsed = (System.nanoTime() - start) / 1_000
            logExit(call, "/5kB", elapsed)
        }
        get("/50kB") {
            val start = System.nanoTime()
            logEntry(call, "/50kB")
            call.respondFile(File("resources/50kB.html"))
            val elapsed = (System.nanoTime() - start) / 1_000
            logExit(call, "/50kB", elapsed)
        }

        get("/500kB") {
            val start = System.nanoTime()
            logEntry(call, "/500kB")
            call.respondFile(File("resources/500kB.html"))
            val elapsed = (System.nanoTime() - start) / 1_000
            logExit(call, "/500kB", elapsed)
        }
        get("/stats"){
            logEntry(call, "/stats")

            if(call.request.queryParameters["filesize"] != null){
                val responseTimes = when(call.request.queryParameters["filesize"]) {
                    "5" -> responseTimes5kB
                    "50" -> responseTimes50kB
                    "500" -> responseTimes500kB
                    else -> mutableListOf()
                }
                call.respondText(
                    Json.encodeToString(responseTimes),
                    ContentType.Application.Json
                )
            } else{
                call.respondFile(File("resources/stats.html"))
            }
        }

        get("/clear"){
            num_of_requests = 0
            responseTimes5kB.clear()
            responseTimes50kB.clear()
            responseTimes500kB.clear()
            call.respondRedirect("/")
        }
    }
}