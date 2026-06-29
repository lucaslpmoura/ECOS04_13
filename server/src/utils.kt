package com.lucaslpmoura

import io.ktor.server.application.Application
import io.ktor.server.plugins.origin
import io.ktor.server.routing.RoutingCall
import java.time.LocalDateTime
import java.time.format.DateTimeFormatter

val responseTimes5kB : MutableList<MutableMap<String, String>> = mutableListOf()
val responseTimes50kB : MutableList<MutableMap<String, String>> = mutableListOf()
val responseTimes500kB : MutableList<MutableMap<String, String>> = mutableListOf()

var num_of_requests : Int = 0
fun Application.logEntry(call: RoutingCall, route: String) {
    environment.log.info("Client at ${call.request.origin.remoteHost} requested route ${route}")
}

fun Application.logExit(call: RoutingCall, route: String, time: Long) {
    environment.log.info("Client at ${call.request.origin.remoteHost} served route $route after $time us")

    val log = mutableMapOf<String, String>()
    log["val"] = time.toString()
    log["ts"] = LocalDateTime.now().format(DateTimeFormatter.ofPattern("HH:mm:ss.SSS"))

    when(route){
        "/5kB" -> responseTimes5kB.add(log)
        "/50kB" -> responseTimes50kB.add(log)
        "/500kB" -> responseTimes500kB.add(log)

    }

    num_of_requests++
    environment.log.info("Served $num_of_requests requests so far.")
}