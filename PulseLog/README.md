# PulseLog · Linux telemetry in C++20

How busy was the host while a set of logs was being read? Run a single sample with a compiler supporting C++20 and GNU Make on Linux.

```sh
make test
./pulselog example.txt example.txt
```

The sample contains one INFO, two WARN, one ERROR and one unclassified line. Pass up to 16 trusted regular text files. The program counts exact uppercase severity prefixes and reports by argument number in input order. It never prints log bodies. An unreadable input returns a nonzero exit status.

Each file gets a scoped jthread and a preallocated result slot. Memory scales with the longest line in each worker. The CPU interval spans processing plus 250 ms. The first eight /proc/stat counters exclude duplicate guest time. Idle includes I/O wait. MemAvailable is a host estimate, not a container limit. This is a snapshot. Avoid streams, devices and files with unbounded lines.
