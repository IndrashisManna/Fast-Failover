#include <core.p4>
#include <v1model.p4>

// ───────────────────────────── Headers ─────────────────────────────
header ethernet_t {
    bit<48> dstAddr;
    bit<48> srcAddr;
    bit<16> etherType;
}

header ipv4_t {
    bit<4> version;
    bit<4> ihl;
    bit<8> diffserv;
    bit<16> totalLen;
    bit<16> identification;
    bit<3> flags;
    bit<13> fragOffset;
    bit<8> ttl;
    bit<8> protocol;
    bit<16> hdrChecksum;
    bit<32> srcAddr;
    bit<32> dstAddr;
}

// ───────────────────────────── Metadata ─────────────────────────────
struct metadata_t {
    bit<1> link_fail; // Used to trigger backup path
}

struct headers {
    ethernet_t ethernet;
    ipv4_t ipv4;
    // Add more headers if needed
    bool valid;
}

parser MyParser(packet_in packet,
                out headers hdr,
                inout metadata_t meta,
                inout standard_metadata_t standard_metadata) {
    state start {
        packet.extract(hdr.ethernet);
        transition select(hdr.ethernet.etherType) {
            0x0800: parse_ipv4;
            default: accept;
        }
    }

    state parse_ipv4 {
        packet.extract(hdr.ipv4);
        transition accept;
    }
}

// ───────────────────────────── Actions ─────────────────────────────
action set_egress_port(bit<9> port) {
    standard_metadata.egress_spec = port;
}

action set_backup_port(bit<9> port) {
    standard_metadata.egress_spec = port;
}

action drop() {
    mark_to_drop();
}

// ───────────────────────────── Tables ─────────────────────────────
table ipv4_lpm {
    key = {
        hdr.ipv4.dstAddr: lpm;
    }
    actions = {
        set_egress_port;
        drop;
        NoAction;
    }
    size = 1024;
    default_action = NoAction();
}

table failover_tbl {
    key = {
        meta.link_fail: exact;
    }
    actions = {
        set_backup_port;
        NoAction;
    }
    size = 2;
    default_action = NoAction();
}

// ───────────────────────────── Control Logic ─────────────────────────────
control MyIngress(inout headers hdr,
                  inout metadata_t meta,
                  inout standard_metadata_t standard_metadata) {

    apply {
        if (meta.link_fail == 1) {
            apply(failover_tbl);
        } else {
            apply(ipv4_lpm);
        }
    }
}

control MyEgress(inout headers hdr,
                 inout metadata_t meta,
                 inout standard_metadata_t standard_metadata) { apply {} }

control MyDeparser(packet_out packet, in headers hdr) {
    apply {
        packet.emit(hdr.ethernet);
        packet.emit(hdr.ipv4);
    }
}

V1Switch(MyParser(), MyIngress(), MyEgress(), MyDeparser()) main;
