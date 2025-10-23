# ASGI / WSGI Demo

Two simple ASGI and WSGI applications to compare Python/web interface protocols and their implementations.

Both the ASGI and WSGI app have a single route `/<sleep_for_ms:int>` that will sleep for the provided number of milliseconds and then returns a 200 OK response.

The apps also verify that no additional threads have been launched, since this hinders WSGI/ASGI comparisons.

## WSGI

You can run the wsgi application using a server like gunicorn or uwsgi. If you do a couple concurrent requests, you'll notice that they're handled one by one.
A simple demo can be performed using `curl` and shell jobs.

We run the server like this:

```
uv run gunicorn wsgi:app -w 1
```

Next we do a couple concurrent requests with `curl`:

```
$ for i in $(seq 10) ; do ( time curl localhost:8000/1000 & ) done
real	0m1.004s
user	0m0.000s
sys	0m0.004s

real	0m2.004s
user	0m0.001s
sys	0m0.003s

real	0m3.004s
user	0m0.002s
sys	0m0.002s

real	0m4.003s
user	0m0.001s
sys	0m0.002s

real	0m5.003s
user	0m0.001s
sys	0m0.003s

real	0m6.003s
user	0m0.002s
sys	0m0.002s

real	0m7.002s
user	0m0.000s
sys	0m0.003s

real	0m8.002s
user	0m0.001s
sys	0m0.002s

real	0m9.001s
user	0m0.001s
sys	0m0.002s

real	0m10.001s
user	0m0.001s
sys	0m0.002s
```

Every job takes 1 second longer than the last, because we only have a single worker and with WSGI the `sleep` call blocks the worker.

## ASGI

The ASGI app you can run with `uvicorn`:

```
uv run uvicorn asgi:app --workers 1
```

Or `gunicorn` with `uvicorn` workers:

```
uv run gunicorn asgi:app -w 1 -k uvicorn.workers.UvicornWorker
```

I'll use `gunicorn` with `uvicorn` workers to run the test:

```
$ for i in $(seq 10) ; do ( time curl localhost:8000/1000 & ) done
real	0m1.005s
user	0m0.001s
sys	0m0.003s

real	0m1.005s
user	0m0.002s
sys	0m0.002s

real	0m1.004s
user	0m0.002s
sys	0m0.001s

real	0m1.004s
user	0m0.002s
sys	0m0.002s

real	0m1.004s
user	0m0.002s
sys	0m0.001s

real	0m1.004s
user	0m0.000s
sys	0m0.003s

real	0m1.004s
user	0m0.001s
sys	0m0.002s

real	0m1.005s
user	0m0.000s
sys	0m0.003s

real	0m1.004s
user	0m0.000s
sys	0m0.003s

real	0m1.004s
user	0m0.001s
sys	0m0.002s
```

Despite only having a single worker, the `await sleep` call did not block the worker, instead the task could be set aside until the sleep completed and other requests could be accepted.

If you run this yourself you'll see all the `time` reports appear nearly simultaneously after a one second delay.
