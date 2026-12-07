function getCookie(name) {

    let cookieValue = null;

    if (document.cookie && document.cookie !== '') {

        const cookies = document.cookie.split(';');

        for (let i = 0; i < cookies.length; i++) {

            const cookie = cookies[i].trim();

            if (
                cookie.substring(0, name.length + 1) ===
                (name + '=')
            ) {

                cookieValue = decodeURIComponent(
                    cookie.substring(name.length + 1)
                );

                break;
            }
        }
    }

    return cookieValue;
}

const csrftoken = getCookie('csrftoken');

const API_URL = "/api/tareas/";

async function cargarTareas() {

    try {

        const resp = await fetch(API_URL);

        const data = await resp.json();

        const tbody =
            document.getElementById("tabla-tareas-body");

        tbody.innerHTML = "";

        data.forEach((tarea) => {

            const tr = document.createElement("tr");

            tr.innerHTML = `
                <td>${tarea.id}</td>

                <td>${tarea.nombre_tarea}</td>

                <td>${tarea.descripcion_tarea}</td>

                <td>
                    ${tarea.estado
                        ? "✅ Realizada"
                        : "⏳ Pendiente"}
                </td>

                <td>

                    <button
                        class="boton boton-marcar"
                        onclick="marcarTarea(${tarea.id})">
                        Marcar
                    </button>

                    <button
                        class="boton boton-eliminar"
                        onclick="eliminarTarea(${tarea.id})">
                        Eliminar
                    </button>

                </td>
            `;

            tbody.appendChild(tr);

        });

    } catch (error) {

        console.error(error);

    }

}

async function marcarTarea(id) {

    try {

        const resp = await fetch(
            `/api/tareas/${id}/`,
            {
                method: "PATCH",

                headers: {
                    "Content-Type": "application/json",
                    "X-CSRFToken": csrftoken
                },

                body: JSON.stringify({
                    estado: true
                })
            }
        );

        if (resp.ok) {

            cargarTareas();

        }

    } catch (error) {

        console.error(error);

    }

}

async function eliminarTarea(id) {

    const confirmar = confirm(
        "¿Deseas eliminar esta tarea?"
    );

    if (!confirmar) {
        return;
    }

    try {

        const resp = await fetch(
            `/api/tareas/${id}/`,
            {
                method: "DELETE",

                headers: {
                    "X-CSRFToken": csrftoken
                }
            }
        );

        if (resp.ok) {

            cargarTareas();

        }

    } catch (error) {

        console.error(error);

    }

}

document
.getElementById("form-tarea-api")
.addEventListener("submit", async function (e) {

    e.preventDefault();

    const nombre =
        document.getElementById("api_nombre").value;

    const descripcion =
        document.getElementById("api_descripcion").value;

    try {

        const resp = await fetch(API_URL, {

            method: "POST",

            headers: {
                "Content-Type": "application/json",
                "Accept": "application/json",
                "X-CSRFToken": csrftoken
            },

            body: JSON.stringify({
                nombre_tarea: nombre,
                descripcion_tarea: descripcion
            })

        });

        if (resp.ok) {

            this.reset();

            cargarTareas();

        } else {

            const error = await resp.json();

            alert(
                JSON.stringify(
                    error,
                    null,
                    2
                )
            );

        }

    } catch (error) {

        console.error(error);

    }

});

cargarTareas();