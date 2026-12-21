# Case File 8: Root Chain

Every one of DriftwoodPay's seven earlier incidents got written up,
filed, and treated as unrelated. They weren't really isolated this
whole time -- the same WebView bridge pattern that leaked a session
token in Case File 4 leaks something else here: the address and key
of a service that was never supposed to be reachable from outside the
internal network at all. One SSRF in that service later, "internal
only" turns out to have meant "internal caller header," and nothing
ever checked where that header actually came from.
