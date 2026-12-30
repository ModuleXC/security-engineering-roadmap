rule Training_Marker_Only
{
    meta:
        description = "Harmless text-only classroom marker, not a malware signature"
    strings:
        $a = "TRAINING_CASE_42" ascii
        $b = "REVIEW_FIXTURE" ascii
    condition:
        filesize < 4096 and all of them
}
