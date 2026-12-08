"use client";

import { useCallback, useEffect, useRef, useState } from "react";

export type GalleryImage = { src: string; alt: string };

/**
 * Click-to-enlarge gallery for the Custom Luxury Safes page.
 *
 * Three columns on desktop and two on mobile, as the handover specifies, with
 * a lightbox offering previous/next and an accessible close control. Arrow
 * keys move between images and Escape closes; focus is moved into the dialog
 * on open and returned to the thumbnail that opened it on close.
 */
export function LuxuryGallery({
  images,
  columns = 3,
  id,
}: {
  images: GalleryImage[];
  columns?: 2 | 3;
  id?: string;
}) {
  const [open, setOpen] = useState<number | null>(null);
  const closeRef = useRef<HTMLButtonElement>(null);
  const openerRef = useRef<HTMLButtonElement | null>(null);

  const close = useCallback(() => setOpen(null), []);
  const step = useCallback(
    (delta: number) => setOpen((i) => (i === null ? i : (i + delta + images.length) % images.length)),
    [images.length]
  );

  useEffect(() => {
    if (open === null) return;
    closeRef.current?.focus();
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") close();
      if (e.key === "ArrowRight") step(1);
      if (e.key === "ArrowLeft") step(-1);
    };
    document.addEventListener("keydown", onKey);
    const { overflow } = document.body.style;
    document.body.style.overflow = "hidden";
    return () => {
      document.removeEventListener("keydown", onKey);
      document.body.style.overflow = overflow;
    };
  }, [open, close, step]);

  // Return focus to the thumbnail that opened the lightbox.
  useEffect(() => {
    if (open === null) openerRef.current?.focus();
  }, [open]);

  const current = open === null ? null : images[open];
  const gridCols = columns === 2 ? "sm:grid-cols-2" : "grid-cols-2 lg:grid-cols-3";

  return (
    <>
      <div id={id} className={`grid gap-4 ${gridCols}`}>
        {images.map((image, i) => (
          <button
            key={image.src}
            type="button"
            onClick={(e) => {
              openerRef.current = e.currentTarget;
              setOpen(i);
            }}
            className="group block overflow-hidden rounded-2xl border border-white/10 bg-white/5 transition-colors hover:border-[#d8c9a8]/50"
            aria-label={`Enlarge: ${image.alt}`}
          >
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img
              src={image.src}
              alt={image.alt}
              loading="lazy"
              className="aspect-square w-full object-cover transition-transform duration-700 group-hover:scale-[1.04]"
            />
          </button>
        ))}
      </div>

      {current && (
        <div
          role="dialog"
          aria-modal="true"
          aria-label={current.alt}
          className="fixed inset-0 z-50 flex items-center justify-center bg-black/90 p-4"
          onClick={close}
        >
          <button
            ref={closeRef}
            type="button"
            onClick={close}
            aria-label="Close image viewer"
            className="absolute right-4 top-4 flex h-11 w-11 items-center justify-center rounded-full border border-white/25 text-2xl leading-none text-white transition-colors hover:border-white hover:bg-white/10"
          >
            ×
          </button>

          {images.length > 1 && (
            <>
              <button
                type="button"
                onClick={(e) => {
                  e.stopPropagation();
                  step(-1);
                }}
                aria-label="Previous image"
                className="absolute left-3 top-1/2 flex h-11 w-11 -translate-y-1/2 items-center justify-center rounded-full border border-white/25 text-2xl leading-none text-white transition-colors hover:border-white hover:bg-white/10 md:left-6"
              >
                ‹
              </button>
              <button
                type="button"
                onClick={(e) => {
                  e.stopPropagation();
                  step(1);
                }}
                aria-label="Next image"
                className="absolute right-3 top-1/2 flex h-11 w-11 -translate-y-1/2 items-center justify-center rounded-full border border-white/25 text-2xl leading-none text-white transition-colors hover:border-white hover:bg-white/10 md:right-6"
              >
                ›
              </button>
            </>
          )}

          <figure className="max-h-full w-full max-w-5xl" onClick={(e) => e.stopPropagation()}>
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img
              src={current.src}
              alt={current.alt}
              className="mx-auto max-h-[78vh] w-auto max-w-full rounded-xl object-contain"
            />
            <figcaption className="mt-4 text-center text-[13.5px] text-white/70">
              {current.alt}
              {images.length > 1 && (
                <span className="ml-2 text-white/40">
                  {open! + 1} / {images.length}
                </span>
              )}
            </figcaption>
          </figure>
        </div>
      )}
    </>
  );
}
