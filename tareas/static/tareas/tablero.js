const API = "/api/tareas/";

const ESTADOS = [
    "PENDIENTE",
    "EN_PROGRESO",
    "COMPLETADA"
];

function obtenerCookie(nombre) {
    const cookies = document.cookie.split(";");

    for (const cookie of cookies) {
        const [clave, ...valor] = cookie.trim().split("=");

        if (clave === nombre) {
            return decodeURIComponent(valor.join("="));
        }
    }

    return "";
}

function mostrarMensaje(texto) {
    document.getElementById("mensaje").textContent = texto;
}

function actualizarIndicadores(tareas) {
    document.getElementById("total").textContent =
        tareas.length;

    document.getElementById("pendientes").textContent =
        tareas.filter(
            tarea => tarea.estado === "PENDIENTE"
        ).length;

    document.getElementById("progreso").textContent =
        tareas.filter(
            tarea => tarea.estado === "EN_PROGRESO"
        ).length;

    document.getElementById("completadas").textContent =
        tareas.filter(
            tarea => tarea.estado === "COMPLETADA"
        ).length;
}

function crearTarjeta(tarea) {
    const tarjeta = document.createElement("article");
    tarjeta.className = "tarjeta";

    const titulo = document.createElement("h3");
    titulo.textContent = tarea.titulo;

    const descripcion = document.createElement("p");
    descripcion.textContent =
        tarea.descripcion || "Sin descripción";

    const prioridad = document.createElement("span");
    prioridad.className = `prioridad ${tarea.prioridad}`;
    prioridad.textContent = tarea.prioridad;

    const selector = document.createElement("select");

    selector.setAttribute(
        "aria-label",
        `Estado de ${tarea.titulo}`
    );

    for (const estado of ESTADOS) {
        const opcion = document.createElement("option");

        opcion.value = estado;
        opcion.textContent = estado.replaceAll("_", " ");

        if (estado === tarea.estado) {
            opcion.selected = true;
        }

        selector.appendChild(opcion);
    }

    selector.disabled = !PUEDE_EDITAR;
    selector.addEventListener("change", async () => {
        const estadoAnterior = tarea.estado;

        selector.disabled = true;

        try {
            const respuesta = await fetch(
                `${API}${tarea.id}/`,
                {
                    method: "PATCH",
                    credentials: "same-origin",
                    headers: {
                        "Content-Type": "application/json",
                        "X-CSRFToken": obtenerCookie("csrftoken")
                    },
                    body: JSON.stringify({
                        estado: selector.value
                    })
                }
            );

            if (!respuesta.ok) {
                throw new Error(
                    `HTTP ${respuesta.status}`
                );
            }

            await cargarTareas();

        } catch (error) {
            selector.value = estadoAnterior;

            mostrarMensaje(
                `No fue posible actualizar la tarea: ${error.message}`
            );

        } finally {
            selector.disabled = false;
        }
    });

    tarjeta.append(
        titulo,
        descripcion,
        prioridad,
        selector
    );

    return tarjeta;
}

async function cargarTareas() {
    try {
        mostrarMensaje("");

        const respuesta = await fetch(API, {
            credentials: "same-origin"
        });

        if (!respuesta.ok) {
            throw new Error(
                `Error al consultar tareas: HTTP ${respuesta.status}`
            );
        }

        const datos = await respuesta.json();

        const tareas = Array.isArray(datos)
            ? datos
            : datos.results;

        if (!Array.isArray(tareas)) {
            throw new Error("Formato de respuesta inesperado");
        }

        for (const estado of ESTADOS) {
            document.getElementById(estado).replaceChildren();
        }

        actualizarIndicadores(tareas);

        for (const tarea of tareas) {
            const columna = document.getElementById(
                tarea.estado
            );

            if (columna) {
                columna.appendChild(
                    crearTarjeta(tarea)
                );
            }
        }

    } catch (error) {
        mostrarMensaje(error.message);
    }
}

document.getElementById("actualizar")
    .addEventListener("click", cargarTareas);

cargarTareas();
async function cargarSprints() {
    const selector = document.getElementById("nuevo-sprint");

    if (!selector) {
        return;
    }

    try {
        const respuesta = await fetch("/api/sprints/", {
            credentials: "same-origin"
        });

        if (!respuesta.ok) {
            throw new Error(`HTTP ${respuesta.status}`);
        }

        const datos = await respuesta.json();

        const sprints = Array.isArray(datos)
            ? datos
            : datos.results;

        if (!Array.isArray(sprints)) {
            throw new Error("Respuesta inesperada");
        }

        for (const sprint of sprints) {
            const opcion = document.createElement("option");

            opcion.value = sprint.id;
            opcion.textContent = sprint.nombre;

            selector.appendChild(opcion);
        }

    } catch (error) {
        mostrarMensaje(
            `Error al cargar sprints: ${error.message}`
        );
    }
}


async function crearTarea(evento) {
    evento.preventDefault();

    const titulo = document.getElementById("nuevo-titulo").value.trim();

    const descripcion = document.getElementById(
        "nueva-descripcion"
    ).value.trim();

    const sprint = Number(
        document.getElementById("nuevo-sprint").value
    );

    const prioridad = document.getElementById(
        "nueva-prioridad"
    ).value;

    if (!titulo || !sprint) {
        mostrarMensaje("Completa el titulo y selecciona un sprint.");
        return;
    }

    const boton = evento.submitter;

    if (boton) {
        boton.disabled = true;
    }

    try {
        const respuesta = await fetch("/api/tareas/", {
            method: "POST",
            credentials: "same-origin",
            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": obtenerCookie("csrftoken")
            },
            body: JSON.stringify({
                titulo: titulo,
                descripcion: descripcion,
                sprint: sprint,
                prioridad: prioridad,
                estado: "PENDIENTE"
            })
        });

        if (!respuesta.ok) {
            throw new Error(`HTTP ${respuesta.status}`);
        }

        evento.target.reset();

        await cargarTareas();

    } catch (error) {
        mostrarMensaje(
            `No fue posible crear la tarea: ${error.message}`
        );

    } finally {
        if (boton) {
            boton.disabled = false;
        }
    }
}


const formulario = document.getElementById("form-crear-tarea");

if (formulario) {
    formulario.addEventListener("submit", crearTarea);
    cargarSprints();
}