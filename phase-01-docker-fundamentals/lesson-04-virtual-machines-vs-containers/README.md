# 1.4 · Virtual machines vs containers

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### How a VM changes the picture

A hypervisor allocates virtual CPUs, memory, disks and network interfaces to each virtual machine. A Type 1 hypervisor such as Hyper-V runs directly above hardware. A hosted system such as VirtualBox is commonly described as Type 2. A cloud VM can itself host Docker.

```mermaid
flowchart TD
    A[Windows laptop] --> B[Docker Desktop with WSL 2]
    B --> C[Linux kernel]
    C --> D[FastAPI container]
    C --> E[Redis container]
    C --> F[PostgreSQL container]
```


- **Python venv** gives one project its own installed Python packages. Use it for experiments on a machine with the right interpreter and system libraries.
- **Container** gives an application its own filesystem view, processes and network settings. Use it to package an API with its system dependencies.
- **Virtual machine** boots a guest OS with its own kernel. Use it when you need a different kernel or a separate operating system.

On Windows, Docker Desktop commonly runs Linux containers through WSL 2. Those containers share a Linux kernel. Namespaces control which processes, mounts and network interfaces a container sees. Control groups, or cgroups, account for resources and enforce limits such as memory.

**Full saved reading** · [Lesson 02 · Choose the right isolation](../../references/saved-course/lessons/02.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-03-problems-before-docker/README.md) · [Next lesson](../lesson-05-virtual-environment-vs-docker/README.md)
