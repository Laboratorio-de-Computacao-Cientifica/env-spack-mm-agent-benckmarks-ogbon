# Relatorio de Infraestrutura

- Gerado em: 2026-12-21T19:29:52.124353+00:00

## Hardware

- Host: `login5`
- SO: Red Hat Enterprise Linux 8.8 (Ootpa) (kernel 4.18.0-477.27.1.el8_8.x86_64, x86_64)
- CPU: Intel(R) Xeon(R) Gold 6240 CPU @ 2.60GHz — 2 sockets x 18 cores x 2 threads = 72 CPUs logicas, 2 NUMA
- Memoria: 385081 MB

### GPUs

- gpu0: Tesla V100-PCIE-32GB (32768 MiB, driver 560.35.03, cc 7.0, uuid GPU-07fca61e-77b9-094b-0dc5-b0c09aa02a27)
- gpu1: Tesla V100-PCIE-32GB (32768 MiB, driver 560.35.03, cc 7.0, uuid GPU-a27fb709-4737-57b7-b2f5-78b43e5e506d)
- gpu2: Tesla V100-PCIE-32GB (32768 MiB, driver 560.35.03, cc 7.0, uuid GPU-fc31eff9-25fc-e522-3621-2f50d9ca9e06)

### Armazenamento

- /dev: 188G total, 188G livre (0%) [devtmpfs]
- /dev/shm: 189G total, 188G livre (1%) [tmpfs]
- /run: 189G total, 187G livre (1%) [tmpfs]
- /sys/fs/cgroup: 189G total, 189G livre (0%) [tmpfs]
- /: 893G total, 870G livre (3%) [/dev/dm-0]
- /boot: 1016M total, 656M livre (36%) [/dev/md125]
- /boot/efi: 256M total, 256M livre (1%) [/dev/md127]
- /run/user/42: 38G total, 38G livre (1%) [tmpfs]
- /opt/fast: 3.0T total, 2.9T livre (1%) [10.20.200.11:/export/opt-fast]
- /home/cimatec: 120T total, 44T livre (62%) [10.20.200.11:/export/home-cimatec]
- /opt/share: 50T total, 22T livre (56%) [10.20.200.11:/export/opt-share]
- /home/petrobr: 120T total, 65T livre (44%) [10.20.200.11:/export/home-petro]
- /petrobr: 1009T total, 285T livre (72%) [10.20.1.102@o2ib:10.20.1.103@o2ib:/cls01063/petrobr]
- /scratch: 1009T total, 285T livre (72%) [10.20.1.102@o2ib:10.20.1.103@o2ib:/cls01063/scratch]
- /parceirosbr: 1009T total, 285T livre (72%) [10.20.1.102@o2ib:10.20.1.103@o2ib:/cls01063/parceirosbr]
- /public: 1009T total, 285T livre (72%) [10.20.1.102@o2ib:10.20.1.103@o2ib:/cls01063/public]
- /run/user/9726: 38G total, 38G livre (0%) [tmpfs]
- /run/user/9627: 38G total, 38G livre (0%) [tmpfs]
- /run/user/9667: 38G total, 38G livre (0%) [tmpfs]
- /run/user/9664: 38G total, 38G livre (1%) [tmpfs]
- /run/user/9631: 38G total, 38G livre (0%) [tmpfs]
- /run/user/9743: 38G total, 38G livre (0%) [tmpfs]
- /run/user/9715: 38G total, 38G livre (1%) [tmpfs]
- /run/user/9727: 38G total, 38G livre (1%) [tmpfs]
- /run/user/9537: 38G total, 38G livre (0%) [tmpfs]
- /run/user/9766: 38G total, 38G livre (1%) [tmpfs]
- /run/user/9763: 38G total, 38G livre (1%) [tmpfs]
- /run/user/9525: 38G total, 38G livre (1%) [tmpfs]

## Software

- Python: 3.11.15 (/home/cimatec/william.vianna/hpc-benchmark-venv/bin/python3), numpy 2.4.6
- Java: 1.8.0_392 (JAVA_HOME=/usr/lib/jvm/java-1.8.0-openjdk-1.8.0.392.b08-4.el8.x86_64/jre)
- Spark: 3.5.3 (SPARK_HOME=None, spark-submit=/home/cimatec/william.vianna/hpc-benchmark-venv/bin/spark-submit, pyspark=3.5.3)
- CUDA: 12.6 (nvcc=None, driver=560.35.03)
- gcc: 8.5.0 | OpenMPI: None
- Modulos: None | carregados: ['python/3.11.15']
- Spack: None

## Slurm

- Versao: 23.11.1-BullSequana.1.1 | cluster: ogbon
- SelectType: select/cons_tres | GresTypes: gpu
- Nos com GPU (GRES): nenhum
- Particoes:
  - `gputestc`: 2 nos x 36 CPUs x 376000 MB, timelimit=infinite, gres=None
  - `gpulongc`: 24 nos x 36 CPUs x 376000 MB, timelimit=infinite, gres=None
  - `cpulongc`: 9 nos x 36 CPUs x 376000 MB, timelimit=infinite, gres=None
- Job atual: None (particao None, no None)

