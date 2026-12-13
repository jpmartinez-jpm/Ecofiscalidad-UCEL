/**
 * Agrupa los pines que se taparían entre sí. Trabaja en píxeles del zoom actual:
 * junta de a dos los grupos superpuestos más cercanos hasta que no quede ninguno.
 * Los grupos que quedarían debajo de un pin fijo se corren arriba o abajo de él;
 * los pines sueltos no se mueven, porque marcan un lugar exacto.
 */
export interface PinEnPixeles<T> {
  item: T;
  x: number;
  y: number;
  ancho: number;
  alto: number;
  /** Un pin fijo (el seleccionado) nunca se agrupa. */
  fijo?: boolean;
}

export interface GrupoPines<T> {
  items: T[];
  x: number;
  y: number;
}

export function agruparPines<T>(
  pines: PinEnPixeles<T>[],
  tamanoGrupo: (cantidad: number) => { ancho: number; alto: number }
): GrupoPines<T>[] {
  const grupos = pines.map(({ item, ...caja }) => ({ items: [item], ...caja }));

  const apartarDeFijos = () => {
    let movio = false;
    for (const f of grupos.filter((g) => g.fijo)) {
      for (const g of grupos) {
        if (g.items.length < 2) continue;
        const separacion = (f.alto + g.alto) / 2;
        if (Math.abs(g.x - f.x) >= (f.ancho + g.ancho) / 2 || Math.abs(g.y - f.y) >= separacion) continue;
        g.y = f.y + (g.y < f.y ? -separacion : separacion);
        movio = true;
      }
    }
    return movio;
  };

  let vueltas = 0;
  for (;;) {
    let mejor: [number, number] | null = null;
    let menorDistancia = Infinity;
    for (let i = 0; i < grupos.length; i++) {
      const a = grupos[i];
      if (a.fijo) continue;
      for (let j = i + 1; j < grupos.length; j++) {
        const b = grupos[j];
        if (b.fijo) continue;
        const dx = Math.abs(a.x - b.x);
        const dy = Math.abs(a.y - b.y);
        if (dx >= (a.ancho + b.ancho) / 2 || dy >= (a.alto + b.alto) / 2) continue;
        const distancia = dx * dx + dy * dy;
        if (distancia < menorDistancia) {
          menorDistancia = distancia;
          mejor = [i, j];
        }
      }
    }
    if (!mejor) {
      if (vueltas++ < 5 && apartarDeFijos()) continue;
      break;
    }

    const [a, b] = [grupos[mejor[0]], grupos[mejor[1]]];
    const total = a.items.length + b.items.length;
    grupos[mejor[0]] = {
      items: [...a.items, ...b.items],
      x: (a.x * a.items.length + b.x * b.items.length) / total,
      y: (a.y * a.items.length + b.y * b.items.length) / total,
      ...tamanoGrupo(total),
    };
    grupos.splice(mejor[1], 1);
  }

  return grupos.map(({ items, x, y }) => ({ items, x, y }));
}
