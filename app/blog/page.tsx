import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { GetQuoteButton } from "@/components/cta";
import { getBlog } from "@/lib/blog";
import { ArrowIcon } from "@/components/icons";
import { pageMetadata } from "@/lib/seo";

const blog = getBlog();

export const metadata = pageMetadata({
  title: blog.index.seo.title.replace(" | Salvado", ""),
  description: blog.index.seo.description,
  path: "/blog",
  keywords: [
    "safe buying guide Lebanon",
    "jewellery store safe Lebanon",
    "luxury safe Lebanon",
    "vault door guide Lebanon",
  ],
});

export default function BlogPage() {
  const { index, articles } = blog;

  return (
    <>
      <section className="bg-ink">
        <div className="container-x py-20 md:py-24">
          <Reveal className="max-w-2xl">
            <p className="mb-4 text-[12px] font-bold uppercase tracking-[0.18em] text-brand">{index.eyebrow}</p>
            <h1 className="font-display text-4xl font-bold leading-[1.1] text-white md:text-[52px]">
              {index.title}
            </h1>
            <p className="mt-5 max-w-xl text-[16px] leading-relaxed text-white/80">{index.intro}</p>
            <GetQuoteButton variant="primaryLight" className="mt-8" />
          </Reveal>
        </div>
      </section>

      <section className="bg-white">
        <div className="container-x py-16 md:py-24">
          <div className="grid gap-6 sm:grid-cols-2">
            {articles.map((article, i) => (
              <Reveal key={article.slug} delay={(i % 2) * 80}>
                <article className="group flex h-full flex-col overflow-hidden rounded-2xl border border-line bg-white shadow-card transition-all duration-300 hover:-translate-y-1 hover:border-brand/30 hover:shadow-soft">
                  <Link
                    href={`/blog/${article.slug}`}
                    className="block aspect-[16/10] overflow-hidden bg-surface"
                    aria-label={`Read ${article.title}`}
                  >
                    {/* eslint-disable-next-line @next/next/no-img-element */}
                    <img
                      src={article.thumbnail.src}
                      alt={article.thumbnail.alt}
                      loading="lazy"
                      className="h-full w-full object-cover transition-transform duration-700 group-hover:scale-[1.04]"
                    />
                  </Link>
                  <div className="flex flex-1 flex-col p-6">
                    <h2 className="font-display text-[21px] font-bold leading-tight text-ink transition-colors group-hover:text-brand">
                      <Link href={`/blog/${article.slug}`}>{article.title}</Link>
                    </h2>
                    <p className="mt-3 text-[14.5px] leading-relaxed text-ink-2">{article.excerpt}</p>
                    <Link
                      href={`/blog/${article.slug}`}
                      className="mt-auto inline-flex items-center gap-2 pt-6 text-[14px] font-semibold text-brand"
                    >
                      Read Article
                      <ArrowIcon width={15} height={15} />
                    </Link>
                  </div>
                </article>
              </Reveal>
            ))}
          </div>
        </div>
      </section>
    </>
  );
}
