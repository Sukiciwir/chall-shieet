FROM python:3.11-slim
WORKDIR /app

RUN apt-get update && \
  apt-get install -y --no-install-recommends xxd && \
  rm -rf /var/lib/apt/lists/*

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY . /app
RUN chmod -R a+rX /app

EXPOSE 10000

ENV N_DIRS=50
ENV SUFF_BYTES=8

ENTRYPOINT [ "sh", "-c", "\
  if [ -f /app/flag.txt ]; then mv /app/flag.txt /tmp/flag.txt; fi && \
  \
  rm -f /tmp/dirs.list; touch /tmp/dirs.list; \
  i=0; \
  while [ $i -lt \"$N_DIRS\" ]; do \
    NAME=$(xxd -l $SUFF_BYTES -p /dev/urandom); \
    D=/$(printf '%s' \"$NAME\"); \
    mkdir -p \"$D\"; \
    printf '%s\n' \"$D\" >> /tmp/dirs.list; \
    i=$((i+1)); \
  done && \
  \
  TARGET=$(python3 -c 'import sys,random; lines=sys.stdin.read().splitlines(); print(random.choice(lines))' < /tmp/dirs.list) && \
  \
  if [ -f /tmp/flag.txt ]; then \
    SUF=$(xxd -l $SUFF_BYTES -p /dev/urandom); \
    NEWNAME=\"flag_${SUF}.txt\"; \
    mv /tmp/flag.txt \"$TARGET/$NEWNAME\"; \
    echo \"[entrypoint] flag moved to: $TARGET/$NEWNAME\"; \
  fi && \
  \
  exec python3 /app/app.py\
"]
