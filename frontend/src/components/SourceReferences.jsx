import Icon from "./Icon.jsx";

export default function SourceReferences({ sources }) {
  if (!sources?.length) return null;
  return (
    <div className="sources">
      <div className="sources-heading"><Icon name="file" size={15} /> Sources</div>
      <div className="source-list">
        {sources.map((source, index) => (
          <div className="source-reference" key={`${source.filename}-${source.page_number}-${index}`}>
            <span className="source-file"><Icon name="documents" size={14} />{source.filename}</span>
            <span>Page {source.page_number}</span>
            <span className="source-distance">Distance {Number(source.distance).toFixed(3)}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
