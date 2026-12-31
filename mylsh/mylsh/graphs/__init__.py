"""**Graphs** provide a natural language interface to graph databases."""

import importlib
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from mylsh.graphs.arangodb_graph import (
        ArangoGraph,
    )
    from mylsh.graphs.falkordb_graph import (
        FalkorDBGraph,
    )
    from mylsh.graphs.gremlin_graph import (
        GremlinGraph,
    )
    from mylsh.graphs.hugegraph import (
        HugeGraph,
    )
    from mylsh.graphs.kuzu_graph import (
        KuzuGraph,
    )
    from mylsh.graphs.memgraph_graph import (
        MemgraphGraph,
    )
    from mylsh.graphs.nebula_graph import (
        NebulaGraph,
    )
    from mylsh.graphs.neo4j_graph import (
        Neo4jGraph,
    )
    from mylsh.graphs.neptune_graph import (
        BaseNeptuneGraph,
        NeptuneAnalyticsGraph,
        NeptuneGraph,
    )
    from mylsh.graphs.neptune_rdf_graph import (
        NeptuneRdfGraph,
    )
    from mylsh.graphs.networkx_graph import (
        NetworkxEntityGraph,
    )
    from mylsh.graphs.ontotext_graphdb_graph import (
        OntotextGraphDBGraph,
    )
    from mylsh.graphs.rdf_graph import (
        RdfGraph,
    )
    from mylsh.graphs.tigergraph_graph import (
        TigerGraph,
    )

__all__ = [
    "ArangoGraph",
    "FalkorDBGraph",
    "GremlinGraph",
    "HugeGraph",
    "KuzuGraph",
    "BaseNeptuneGraph",
    "MemgraphGraph",
    "NebulaGraph",
    "Neo4jGraph",
    "NeptuneGraph",
    "NeptuneRdfGraph",
    "NeptuneAnalyticsGraph",
    "NetworkxEntityGraph",
    "OntotextGraphDBGraph",
    "RdfGraph",
    "TigerGraph",
]

_module_lookup = {
    "ArangoGraph": "mylsh.graphs.arangodb_graph",
    "FalkorDBGraph": "mylsh.graphs.falkordb_graph",
    "GremlinGraph": "mylsh.graphs.gremlin_graph",
    "HugeGraph": "mylsh.graphs.hugegraph",
    "KuzuGraph": "mylsh.graphs.kuzu_graph",
    "MemgraphGraph": "mylsh.graphs.memgraph_graph",
    "NebulaGraph": "mylsh.graphs.nebula_graph",
    "Neo4jGraph": "mylsh.graphs.neo4j_graph",
    "BaseNeptuneGraph": "mylsh.graphs.neptune_graph",
    "NeptuneAnalyticsGraph": "mylsh.graphs.neptune_graph",
    "NeptuneGraph": "mylsh.graphs.neptune_graph",
    "NeptuneRdfGraph": "mylsh.graphs.neptune_rdf_graph",
    "NetworkxEntityGraph": "mylsh.graphs.networkx_graph",
    "OntotextGraphDBGraph": "mylsh.graphs.ontotext_graphdb_graph",
    "RdfGraph": "mylsh.graphs.rdf_graph",
    "TigerGraph": "mylsh.graphs.tigergraph_graph",
}


def __getattr__(name: str) -> Any:
    if name in _module_lookup:
        module = importlib.import_module(_module_lookup[name])
        return getattr(module, name)
    raise AttributeError(f"module {__name__} has no attribute {name}")
